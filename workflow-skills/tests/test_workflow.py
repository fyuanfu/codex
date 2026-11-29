"""Exercise the installed commands as a user of a fresh or existing repository."""
import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PACKAGE = Path(__file__).resolve().parents[1]
WORKFLOW = ".agents/skills/workflow-init/scripts/workflow.py"
REQ = "REQ-001"
AC = "REQ-001-AC-01"
SPEC = "management/requirements/REQ-001-calculator/spec.md"
APP = "deliverables/apps/calculator"
INDEX = "deliverables/README.md"


class WorkflowTest(unittest.TestCase):
    def setUp(self):
        workspace = self.enterContext(tempfile.TemporaryDirectory())
        self.root = Path(workspace) / "target"
        self.root.mkdir()
        self.run_command("git", "init", "-q")
        self.run_command("git", "config", "user.name", "Workflow test")
        self.run_command("git", "config", "user.email", "workflow@example.invalid")

    def run_command(self, *arguments, expected=0):
        result = subprocess.run(arguments, cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def workflow(self, *arguments, expected=0):
        result = self.run_command(sys.executable, WORKFLOW, *arguments, expected=expected)
        return json.loads(result.stdout) if result.stdout else result.stderr

    def put(self, name, body):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")

    def commit(self, message):
        self.run_command("git", "add", ".")
        self.run_command("git", "commit", "-qm", message)
        return self.run_command("git", "rev-parse", "HEAD").stdout.strip()

    def install(self, *options, expected=0):
        return self.run_command(sys.executable, str(PACKAGE / "install.py"), *options, expected=expected)

    def docs(self, required=2):
        self.put(SPEC, f"# Calculator\n\n{AC} · output has at most {required} decimal places.\n")
        self.put("management/requirements/REQ-001-calculator/discovery.md", "Business scope confirmed.\n")
        self.put("management/design/REQ-001.md", "Integer arithmetic.\n")
        self.put("management/harness/build/M01-REQ-001.md", "TDD and actual regression.\n")

    def prepare_implementation(self):
        paths = {
            "N02": SPEC,
            "N03": "management/requirements/REQ-001-calculator/discovery.md",
            "N04": "management/ROADMAP.md",
            "N05": "management/design/REQ-001.md",
            "N06": "management/harness/build/M01-REQ-001.md",
            "N07": "management/harness/build/M01-REQ-001.md",
        }
        for node, path in paths.items():
            options = ["--authorized"] if node in {"N03", "N07"} else []
            self.workflow("record", REQ, node, "--artifact", path, *options)

    def run_evidence(self, candidate, ac=AC, expected=0):
        return self.workflow("run-check", REQ, "--candidate", candidate, "--ac", ac,
                             "--cwd", APP, "--authorized", "--",
                             sys.executable, "-B", "verify.py", expected=expected)["evidence"]

    def approve(self, candidate, evidence, expected=0):
        record = "management/harness/acceptance/REQ-001.md"
        self.put(record, f"# Acceptance\n\nApproved exact candidate {candidate}.\n")
        return self.workflow("approve", REQ, "--candidate", candidate, "--artifact", record,
                             "--evidence", evidence, "--authorized", expected=expected)

    def register(self, candidate, version, expected=0):
        return self.workflow("register", REQ, "--candidate", candidate, "--version", version,
                             "--tag", "--authorized", expected=expected)

    def snapshot(self):
        return {p.relative_to(self.root).as_posix(): p.read_bytes()
                for p in self.root.rglob("*") if p.is_file() and ".git" not in p.parts}

    def test_install_preview_repeat_and_v2_content(self):
        self.put("management/WORKFLOW.md", "# 现有工作流\n\nV2 历史。\n")
        self.put("management/PROMPTS.md", "V2 提示词。\n")
        self.put("management/GOALS.md", "# 现有目标\n\n保留。\n")
        self.put("management/harness/build-log.md", "# 历史\n\n历史验收。\n")
        self.put(f"{APP}/calculator.py", "print(5)\n")
        self.install()
        before = self.snapshot()
        self.assertEqual(self.workflow("init", "--preview")["status"], "PREVIEW")
        self.assertEqual(before, self.snapshot())
        self.assertEqual(self.workflow("init")["status"], "READY")
        after = self.snapshot()
        self.assertIn(b"V2", after["management/WORKFLOW.md"])
        self.assertTrue(after["management/harness/build-log.md"].startswith(before["management/harness/build-log.md"]))
        self.assertEqual(after["management/PROMPTS.md"], before["management/PROMPTS.md"])
        self.assertEqual(after[f"{APP}/calculator.py"], before[f"{APP}/calculator.py"])
        self.install()
        self.workflow("init")
        self.assertEqual(after, self.snapshot())

    def test_empty_repository_has_clean_generated_diff(self):
        self.install()
        self.assertEqual(self.workflow("init")["status"], "INSTALLED_AWAITING_CONTEXT")
        self.run_command("git", "add", ".")
        self.run_command("git", "diff", "--cached", "--check")
        self.assertFalse((self.root / "deliverables/apps").exists())

    def test_unmanaged_skill_conflict_preserves_all_files(self):
        self.put(".agents/skills/project-intake/SKILL.md", "user skill")
        before = self.snapshot()
        self.install("--update", expected=1)
        self.assertEqual(before, self.snapshot())

    def test_authorization_order_and_spec_drift(self):
        self.install()
        self.workflow("init")
        self.docs()
        self.workflow("record", REQ, "N06", "--artifact", SPEC, expected=1)
        self.workflow("record", REQ, "N02", "--artifact", SPEC)
        self.workflow("record", REQ, "N03", "--artifact", SPEC, expected=1)
        self.put(SPEC, f"{AC} · changed without updating the registered baseline.\n")
        self.workflow("record", REQ, "N03", "--artifact", SPEC, "--authorized", expected=1)
        self.assertEqual(self.workflow("status", REQ)["next"], "N03")

    def test_candidate_evidence_gate_duplicate_and_change(self):
        self.install()
        self.workflow("init")
        self.docs()
        self.prepare_implementation()
        self.put(f"{APP}/calculator.py", "print('0.67')\n")
        self.put(f"{APP}/verify.py", "from subprocess import check_output\nimport sys\n"
                 "assert check_output([sys.executable, 'calculator.py']).strip() == b'0.67'\n")
        first = self.commit("two places")
        self.put(f"{APP}/calculator.py", "raise SystemExit(7)\n")
        evidence = self.run_evidence(first)
        rejected = self.commit("broken candidate")
        failed = self.run_evidence(rejected, expected=1)
        self.approve(rejected, failed, expected=1)
        self.approve(rejected, evidence, expected=1)
        incomplete = self.run_evidence(first, ac="REQ-001-AC-99")
        self.approve(first, incomplete, expected=1)
        self.approve(first, evidence)
        before = self.snapshot()
        self.register(rejected, "wrong-version", expected=1)
        self.assertEqual(before, self.snapshot())
        self.assertEqual(self.run_command("git", "tag", "--list").stdout, "")
        self.register(first, "v0.1.0")
        self.register(first, "v0.1.0")
        self.assertEqual((self.root / INDEX).read_text(encoding="utf-8").count("`v0.1.0`"), 1)

        change = "management/harness/context/precision.md"
        self.put(change, "Approved three decimal places.\n")
        self.workflow("reopen", REQ, "N02", "--artifact", change, "--authorized")
        self.docs(required=3)
        self.prepare_implementation()
        self.put(f"{APP}/calculator.py", "print('0.667')\n")
        self.put(f"{APP}/verify.py", "from subprocess import check_output\nimport sys\n"
                 "assert check_output([sys.executable, 'calculator.py']).strip() == b'0.667'\n")
        second = self.commit("three places")
        self.approve(second, self.run_evidence(second))
        self.register(second, "v0.2.0")
        self.assertEqual(self.run_command("git", "rev-parse", "v0.1.0^{commit}").stdout.strip(), first)
        self.assertEqual(self.run_command("git", "rev-parse", "v0.2.0^{commit}").stdout.strip(), second)
        self.assertEqual(self.workflow("status", REQ)["next"], None)

    def test_installer_reads_only_pinned_commit_blobs(self):
        source = self.root.parent / "source"
        self.run_command("git", "clone", "--quiet", "--no-local", str(PACKAGE.parent), str(source))
        original = source / "workflow-skills/skills/project-intake/SKILL.md"
        committed = original.read_bytes()
        original.write_bytes(b"Uncommitted source content")
        (original.parent / "untracked.md").write_bytes(b"Untracked source content")
        self.run_command(sys.executable, str(source / "workflow-skills/install.py"))
        installed = self.root / ".agents/skills/project-intake"
        self.assertEqual((installed / "SKILL.md").read_bytes(), committed)
        self.assertFalse((installed / "untracked.md").exists())

    def test_installed_references_exist(self):
        self.install()
        for skill in (self.root / ".agents/skills").glob("*/SKILL.md"):
            for link in re.findall(r"\]\(([^)]+)\)", skill.read_text(encoding="utf-8")):
                self.assertTrue((skill.parent / link).is_file(), f"{skill.name} -> {link}")


if __name__ == "__main__":
    unittest.main()
