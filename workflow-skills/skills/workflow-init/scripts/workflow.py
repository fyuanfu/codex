#!/usr/bin/env python3
"""Check workflow checkpoints and bind executable acceptance evidence to Git commits."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory
from uuid import uuid4
from zipfile import ZipFile

ASSETS = Path(__file__).resolve().parents[1] / "assets"
STAGES = [f"N{number:02d}" for number in range(2, 10)]
SKILLS = {
    "N02": "$requirement-develop", "N03": "$requirement-review",
    "N04": "$requirement-develop", "N05": "$requirement-develop",
    "N06": "$requirement-develop", "N07": "$implementation-run",
    "N08": "$requirement-accept", "N09": "$delivery-register",
}
ENTRIES = {
    "workflow-init", "project-intake", "requirement-develop", "requirement-review",
    "implementation-run", "requirement-accept", "delivery-register",
    "workflow-resume", "requirement-change",
}


def git(root, *arguments):
    result = subprocess.run(["git", "-C", str(root), *arguments], capture_output=True, check=True)
    return result.stdout


def target(root, name):
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or path.drive:
        raise ValueError(f"请使用仓库内的相对路径：{name}")
    current = root
    for part in path.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"路径含符号链接：{name}")
    return current


def relative(root, path):
    return path.relative_to(root).as_posix()


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temp.write(content.encode("utf-8"))
    temp_path = Path(temp.name)
    try:
        temp_path.replace(path)
    finally:
        temp_path.unlink(missing_ok=True)


def dump(path, value):
    write(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def read(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fail(message):
    raise ValueError(message)


@contextmanager
def lock(root):
    path = target(root, "management/harness/.workflow-v4.lock")
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8") as marker:
            marker.write(str(os.getpid()) + "\n")
    except FileExistsError:
        fail(f"另一个写入正在进行。若上次异常终止，确认进程已经退出后可删除锁：{path}")
    try:
        yield
    finally:
        path.unlink()


def initialize(root, args):
    manifest = read(target(root, ".agents/workflow-skills.json"))
    if not isinstance(manifest, dict) or manifest.get("version") != "4.0":
        fail("先安装 V4 Skill 包")
    for name, expected in manifest.get("files", {}).items():
        if digest(target(root, name).read_bytes()) != expected:
            fail(f"安装文件与清单不符：{name}")
    skills = {Path(name).parent.name for name in manifest["files"] if name.endswith("/SKILL.md")}
    if skills != ENTRIES:
        fail("Skill 包入口不完整")
    defaults = read(ASSETS / "baseline.json")
    map_path = target(root, "management/harness/workflow-paths.json")
    mapping = read(map_path, {})
    if not isinstance(mapping, dict) or set(mapping) - set(defaults):
        fail("路径映射含未知职责")
    mapped = {name: target(root, mapping.get(name, name)) for name in defaults}
    workflow = target(root, "management/WORKFLOW.md")
    entrypoints = (ASSETS / "entrypoints.md").read_text(encoding="utf-8")
    start, end = "<!-- workflow-skills-v4:start -->", "<!-- workflow-skills-v4:end -->"
    block = f"{start}\n{entrypoints.rstrip()}\n{end}"
    old = workflow.read_bytes().decode("utf-8") if workflow.exists() else "# 项目工作流\n"
    if (old.count(start) != old.count(end) or old.count(start) > 1
            or start in old and old.index(start) > old.index(end)):
        fail("WORKFLOW.md 的 V4 管理区块不完整或重复")
    next_text = old
    if start not in old:
        heading, _, body = old.partition("\n")
        next_text = f"{heading}\n\n{block}\n" + (f"\n{body}" if body else "")
    elif args.update:
        prefix, _, tail = old.partition(start)
        _, _, suffix = tail.partition(end)
        next_text = prefix + block + suffix
    if workflow in mapped.values() or len(set(mapped.values())) != len(mapped):
        fail("路径映射存在重复地址")
    for path in mapped.values():
        if path.exists() and (not path.is_file() or not path.read_bytes().strip()):
            fail(f"必需文件为空或不是文件：{relative(root, path)}")
        for parent in path.parents:
            if parent == root:
                break
            if parent.exists() and not parent.is_dir():
                fail(f"父路径不是目录：{relative(root, parent)}")
    changes = {mapped[name]: text for name, text in defaults.items() if not mapped[name].exists()}
    if next_text != old or not workflow.exists():
        changes[workflow] = next_text
    if args.preview:
        return {"status": "PREVIEW", "would_write": [relative(root, path) for path in changes]}
    with lock(root):
        for path, text in changes.items():
            write(path, text)
        log = mapped["management/harness/build-log.md"]
        old_log = log.read_bytes().decode("utf-8")
        revision = manifest["source_commit"]
        marker = f"N00 · Skills V4 · {revision}"
        if marker not in old_log:
            separator = "\n" if old_log.endswith("\n") else "\n\n"
            write(log, old_log + separator + f"## {marker}\n\n"
                  f"- {timestamp()}。校验通过，共 {len(skills)} 个 Skill 入口。\n"
                  "- 已核对项目文件和安装清单。后续从工作流索引选择入口。\n")
    goals = mapped["management/GOALS.md"].read_text(encoding="utf-8")
    has_context = goals != defaults["management/GOALS.md"] and "INSTALLED_AWAITING_CONTEXT" not in goals
    return {"status": "READY" if has_context else "INSTALLED_AWAITING_CONTEXT",
            "source_commit": manifest["source_commit"], "written": [relative(root, path) for path in changes],
            "next": "$workflow-resume" if has_context else "$project-intake"}


def state_path(root, requirement):
    if not re.fullmatch(r"REQ-[0-9]{3,}", requirement):
        fail(f"需求编号无效：{requirement}")
    return target(root, f"management/harness/context/{requirement}-workflow.json")


def state(root, requirement):
    return read(state_path(root, requirement), {"requirement": requirement, "events": []})


def active_events(events):
    active = {}
    for event in events:
        node = event["node"]
        if node == "N11":
            active = {key: value for key, value in active.items() if key < event["from"]}
        else:
            active[node] = event
    return active


def next_stage(active):
    return next((stage for stage in STAGES if stage not in active), None)


def save_event(root, requirement, history, event):
    history["events"].append({"at": timestamp(), **event})
    dump(state_path(root, requirement), history)


def status(root, args):
    history = state(root, args.requirement)
    active = active_events(history["events"])
    following = next_stage(active)
    return {"requirement": args.requirement, "next": following, "skill": SKILLS.get(following),
            "active": active, "legacy_or_new": not history["events"]}


def artifact(root, name):
    path = target(root, name)
    content = path.read_bytes()
    if not content.strip():
        fail(f"证据文件为空：{name}")
    return {"path": relative(root, path), "sha256": digest(content)}


def require_approval(args):
    if not args.authorized:
        fail("缺少本次操作所需的明确用户授权")


def record(root, args):
    if args.node in {"N03", "N07"}:
        require_approval(args)
    evidence = artifact(root, args.artifact)
    with lock(root):
        history = state(root, args.requirement)
        active = active_events(history["events"])
        if active.get(args.node, {}).get("artifact") == evidence:
            return {"status": "UNCHANGED", "next": next_stage(active)}
        if args.node != next_stage(active) and not (
            args.node == "N02" and next_stage(active) == "N03"
        ):
            fail(f"当前下一节点为 {next_stage(active)}。回退请先执行 reopen")
        event = {"node": args.node, "artifact": evidence}
        if args.node == "N03":
            event["spec"] = artifact(root, active["N02"]["artifact"]["path"])
            if event["spec"] != active["N02"]["artifact"]:
                fail("已评审规格与 N02 登记不一致，请先更新 N02 基线")
        if args.node in {"N04", "N05", "N06", "N07"}:
            live_spec(root, active)
        save_event(root, args.requirement, history, event)
        active[args.node] = event
    return {"status": "RECORDED", "next": next_stage(active)}


def reopen(root, args):
    require_approval(args)
    evidence = artifact(root, args.artifact)
    with lock(root):
        history = state(root, args.requirement)
        active = active_events(history["events"])
        for event in history["events"]:
            if event["node"] == "N11" and event["artifact"] == evidence and event["from"] == args.node:
                return {"status": "UNCHANGED", "next": next_stage(active)}
        following = next_stage(active)
        if following and args.node > following:
            fail(f"当前尚未完成 {following}，无法从 {args.node} 重开")
        save_event(root, args.requirement, history, {"node": "N11", "from": args.node, "artifact": evidence})
    return {"status": "REOPENED", "next": args.node}


def resolve(root, revision):
    return git(root, "rev-parse", "--verify", "--end-of-options", revision + "^{commit}").decode().strip()


def live_spec(root, active, candidate=None):
    confirmed = active.get("N03", {}).get("spec")
    if not confirmed or artifact(root, confirmed["path"]) != confirmed:
        fail("缺少有效的已确认规格，或规格已变化。请先确认最新规格")
    if candidate and digest(git(root, "show", f"{candidate}:{confirmed['path']}")) != confirmed["sha256"]:
        fail("候选提交中的规格与批准基线不一致")
    return confirmed


def run_check(root, args):
    require_approval(args)
    candidate = resolve(root, args.candidate)
    history = state(root, args.requirement)
    active = active_events(history["events"])
    spec = live_spec(root, active, candidate)
    if "N07" not in active:
        fail("当前实施尚未完成")
    if not args.command:
        fail("需要实际测试命令。用 -- 分隔参数")
    command = args.command
    with TemporaryDirectory(prefix="workflow-candidate-") as tmp:
        isolated = Path(tmp)
        archive = isolated / "source.zip"
        source = isolated / "source"
        git(root, "archive", "--format=zip", f"--output={archive}", candidate)
        with ZipFile(archive) as files:
            files.extractall(source)
        cwd = target(source, args.cwd)
        try:
            result = subprocess.run(command, cwd=cwd, capture_output=True, timeout=args.timeout)
            output = {"returncode": result.returncode,
                      "stdout": result.stdout.decode("utf-8", errors="replace"),
                      "stderr": result.stderr.decode("utf-8", errors="replace")}
        except subprocess.TimeoutExpired as error:
            output = {"returncode": None, "stdout": (error.stdout or b"").decode("utf-8", errors="replace"),
                      "stderr": (error.stderr or b"").decode("utf-8", errors="replace"), "error": "TIMEOUT"}
        except OSError as error:
            output = {"returncode": None, "stdout": "", "stderr": str(error), "error": "NOT_RUN"}
    receipt = target(root, f"management/harness/acceptance/evidence/{args.requirement}-{uuid4().hex}.json")
    dump(receipt, {"requirement": args.requirement, "candidate": candidate, "spec": spec,
                   "cwd": args.cwd, "argv": command, "at": timestamp(),
                   "ac": sorted(set(args.ac)), **output})
    return {"status": "PASS" if output["returncode"] == 0 else "FAIL",
            "evidence": relative(root, receipt), "returncode": output["returncode"]}


def evidence_for(root, requirement, candidate, spec, names):
    collected = []
    covered = set()
    for name in names:
        path = target(root, name)
        if relative(root, path.parent) != "management/harness/acceptance/evidence":
            fail(f"不是验收证据目录中的记录：{name}")
        result = read(path)
        if (not result or result.get("requirement") != requirement
                or result.get("candidate") != candidate or result.get("spec") != spec):
            fail(f"证据与候选版本或需求基线不一致：{name}")
        if result.get("returncode") != 0 or not result.get("argv"):
            fail(f"测试失败或未运行：{name}")
        covered.update(result["ac"])
        collected.append(artifact(root, name))
    content = target(root, spec["path"]).read_text(encoding="utf-8")
    required = set(re.findall(rf"\b{re.escape(requirement)}-AC-[0-9]+\b", content))
    if not required or covered != required:
        fail(f"证据 AC 不匹配。缺少：{sorted(required - covered)}，额外：{sorted(covered - required)}")
    return collected


def approve(root, args):
    require_approval(args)
    candidate = resolve(root, args.candidate)
    with lock(root):
        history = state(root, args.requirement)
        active = active_events(history["events"])
        spec = live_spec(root, active, candidate)
        event = {"node": "N08", "candidate": candidate, "artifact": artifact(root, args.artifact),
                 "evidence": evidence_for(root, args.requirement, candidate, spec, args.evidence)}
        previous = active.get("N08")
        if previous and all(previous.get(key) == value for key, value in event.items()):
            return {"status": "UNCHANGED", "candidate": candidate}
        if next_stage(active) != "N08":
            fail("当前阶段不能批准此候选。新的验收轮次应先重开对应节点")
        save_event(root, args.requirement, history, event)
    return {"status": "APPROVED", "candidate": candidate}


def register(root, args):
    require_approval(args)
    candidate = resolve(root, args.candidate)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.version):
        fail("交付版本无效")
    git(root, "check-ref-format", f"refs/tags/{args.version}")
    unit = target(root, args.unit) if args.unit else None
    if unit is not None and (not unit.is_dir() or not relative(root, unit).startswith("deliverables/")):
        fail("请提供实际存在于 deliverables/ 的交付单元目录")
    if args.milestone and not re.fullmatch(r"M[0-9]+", args.milestone):
        fail("里程碑编号无效")
    with lock(root):
        history = state(root, args.requirement)
        active = active_events(history["events"])
        accepted = active.get("N08")
        if not accepted or accepted["candidate"] != candidate:
            fail("该候选和已批准验收提交不一致，停止登记")
        spec = live_spec(root, active, candidate)
        record_path = accepted["artifact"]["path"]
        if artifact(root, record_path) != accepted["artifact"]:
            fail("批准后验收记录已变化，停止登记")
        if evidence_for(root, args.requirement, candidate, spec,
                        [item["path"] for item in accepted["evidence"]]) != accepted["evidence"]:
            fail("批准后验收证据已变化，停止登记")
        mapping = read(target(root, "management/harness/workflow-paths.json"), {})
        index = target(root, mapping.get("deliverables/README.md", "deliverables/README.md"))
        text = index.read_text(encoding="utf-8")
        link = Path(os.path.relpath(target(root, record_path), index.parent)).as_posix()
        unit_link = f"[源码]({Path(os.path.relpath(unit, index.parent)).as_posix()}/)" if unit else "—"
        milestone = args.milestone or "—"
        row = (f"| {args.requirement} | {milestone} | {unit_link} | `{args.version}` | "
               f"`{candidate}` | [验收记录]({link}) |")
        if row not in text.splitlines() and f"`{args.version}`" in text:
            fail(f"交付版本已经被占用：{args.version}")
        tagged = subprocess.run(["git", "-C", str(root), "show-ref", "--verify", "--quiet",
                                 f"refs/tags/{args.version}"]).returncode
        if not tagged and resolve(root, f"refs/tags/{args.version}") != candidate:
            fail(f"已有标签指向其他提交：{args.version}")
        if tagged not in {0, 1}:
            fail("无法检查现有标签")
        delivered = active.get("N09")
        if delivered and (delivered["version"] != args.version or delivered["candidate"] != candidate):
            fail("当前轮次已交付。新版本请通过 N11 重开")
        if row not in text.splitlines():
            title = "## Skills V4 交付记录"
            table = "| 需求 | 里程碑 | 交付单元 | 版本 | 提交 | 验收记录 |\n|---|---|---|---|---|---|"
            if title not in text:
                text = text.rstrip() + f"\n\n{title}\n\n{table}\n{row}\n"
            else:
                prefix, _, body = text.partition(title)
                match = re.search(r"^#{1,2} ", body, flags=re.M)
                end = match.start() if match else len(body)
                if table not in body[:end]:
                    fail("V4 交付索引格式不匹配")
                suffix = ("\n" + body[end:]) if match else ""
                text = prefix + title + body[:end].rstrip() + "\n" + row + "\n" + suffix
            write(index, text)
        if args.tag and tagged:
            git(root, "tag", "-a", "-m", f"交付 {args.requirement} {args.version}", "--", args.version, candidate)
        if not delivered:
            save_event(root, args.requirement, history,
                       {"node": "N09", "candidate": candidate, "version": args.version,
                        "index": relative(root, index)})
    return {"status": "DELIVERED", "candidate": candidate, "version": args.version}


def parser_for_workflow():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="operation", required=True)

    def mode(name, handler, requirement=True, authorized=False):
        sub = modes.add_parser(name)
        sub.set_defaults(handler=handler)
        if requirement:
            sub.add_argument("requirement")
        if authorized:
            sub.add_argument("--authorized", action="store_true")
        return sub

    init = mode("init", initialize, requirement=False)
    init.add_argument("--preview", action="store_true")
    init.add_argument("--update", action="store_true")
    mode("status", status)
    checkpoint = mode("record", record, authorized=True)
    checkpoint.add_argument("node", choices=STAGES[:6])
    checkpoint.add_argument("--artifact", required=True)
    change = mode("reopen", reopen, authorized=True)
    change.add_argument("node", choices=STAGES[:-1])
    change.add_argument("--artifact", required=True)
    check = mode("run-check", run_check, authorized=True)
    check.add_argument("--candidate", required=True)
    check.add_argument("--ac", action="append", required=True)
    check.add_argument("--cwd", default=".")
    check.add_argument("--timeout", type=int, default=300)
    approve_parser = mode("approve", approve, authorized=True)
    approve_parser.add_argument("--candidate", required=True)
    approve_parser.add_argument("--artifact", required=True)
    approve_parser.add_argument("--evidence", action="append", required=True)
    delivery = mode("register", register, authorized=True)
    delivery.add_argument("--candidate", required=True)
    delivery.add_argument("--version", required=True)
    delivery.add_argument("--tag", action="store_true")
    delivery.add_argument("--milestone")
    delivery.add_argument("--unit")
    return parser


def main():
    parser = parser_for_workflow()
    command = None
    words = sys.argv[1:]
    if words[:1] == ["run-check"] and "--" in words:
        split = words.index("--")
        words, command = words[:split], words[split + 1:]
    args = parser.parse_args(words)
    args.command = command
    try:
        root = Path(os.fsdecode(git(Path.cwd(), "rev-parse", "--show-toplevel")).strip()).resolve()
        if root != Path.cwd().resolve():
            fail(f"请从 Git 根目录调用：{root}")
        result = args.handler(root, args)
        print(json.dumps(result, ensure_ascii=False))
        return int(result["status"] == "FAIL") if "status" in result else 0
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        detail = (os.fsdecode(error.stderr or b"").strip() or str(error)
                  if isinstance(error, subprocess.CalledProcessError) else str(error))
        print(f"工作流检查失败：{detail}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
