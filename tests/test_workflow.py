import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location("workflow", Path(__file__).resolve().parents[1] / "scripts/workflow.py")
workflow = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(workflow)

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(workflow.ROOT / "projects", self.root / "projects")
        shutil.copytree(workflow.ROOT / "shared", self.root / "shared")

    def build(self, kind="image", **kwargs):
        return workflow.assemble(self.root, "demo-product-ad", "CUT01", kind, **kwargs)

    def prompt_path(self):
        return self.root / "projects/demo-product-ad/shots/CUT01/image/C01-IMG-P001.json"

    def test_image(self):
        self.assertIn("Single still", self.build()["prompt"])

    def test_video(self):
        self.assertIn("Five-second", self.build("video")["prompt"])

    def test_type_modules(self):
        for kind, module in [("image", "video"), ("video", "image")]:
            with self.assertRaises(ValueError):
                self.build(kind, modules=[module])

    def test_missing(self):
        self.prompt_path().unlink()
        with self.assertRaises(ValueError):
            self.build()

    def test_missing_brief(self):
        (self.root / "projects/demo-product-ad/BRIEF.md").unlink()
        with self.assertRaises(OSError):
            self.build()

    def test_empty(self):
        path = self.prompt_path()
        data = workflow.load(path)
        data["prompt"] = " "
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(ValueError):
            self.build()

    def test_invalid_inputs(self):
        for project, cut in [("../escape", "CUT01"), ("missing", "CUT01"), ("demo-product-ad", "CUT99"), ("demo-product-ad", "../x")]:
            with self.assertRaises((ValueError, OSError)):
                workflow.assemble(self.root, project, cut, "image")

    def test_filename_id(self):
        path = self.prompt_path()
        path.rename(path.with_name("bad.json"))
        with self.assertRaises(ValueError):
            self.build()

    def test_new_version_preserves_old(self):
        path = self.prompt_path()
        before = path.read_bytes()
        self.assertEqual(workflow.new_version(self.root, "demo-product-ad", "CUT01", "image", "Codex", "specified-by-user", "수정"), "C01-IMG-P002")
        self.assertEqual(path.read_bytes(), before)

    def test_duplicate_create_rejected(self):
        path = self.prompt_path()
        with self.assertRaises(FileExistsError):
            with path.open("x"):
                pass

    def test_historical_module_version_rebuild(self):
        path = self.root / "projects/demo-product-ad/project.json"
        config = workflow.load(path)
        original = config["modules"]["realism"]
        module = self.root / "shared/style/realism-m002.json"
        module.write_text(json.dumps({"version":"M002","targets":["image","video"],"status":"unverified","text":"M002 historical module","constraints":{}}), encoding="utf-8")
        config["modules"]["realism"] = {"versions":{"M001":original,"M002":"shared/style/realism-m002.json"}}
        path.write_text(json.dumps(config), encoding="utf-8")
        p = self.prompt_path()
        data = workflow.load(p)
        before = p.read_bytes()
        rebuilt = self.build(version="C01-IMG-P001")
        self.assertIn("Precise product framing", rebuilt["prompt"])
        self.assertEqual(p.read_bytes(), before)
        data["common_modules"][0]["version"] = "M002"
        p.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("M002 historical module", self.build(version="C01-IMG-P001")["prompt"])

    def test_missing_historical_module_fails(self):
        path = self.root / "projects/demo-product-ad/project.json"
        config = workflow.load(path)
        config["modules"]["realism"] = {"versions":{"M002":"shared/style/missing.json"}}
        path.write_text(json.dumps(config), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing module version realism M001"):
            self.build(version="C01-IMG-P001")

    def test_required_conflict_fails(self):
        path = self.root / "projects/demo-product-ad/shots/CUT01/shot.json"
        data = workflow.load(path)
        data["constraints"]["product"] = "round"
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Required project/shot conflict"):
            self.build()

    def test_review(self):
        self.assertIn("C01-IMG-P001-CLAUDE-R001", self.build()["claude_request"])

    def test_conflict(self):
        path = self.root / "projects/demo-product-ad/shots/CUT01/shot.json"
        data = workflow.load(path)
        data["constraints"]["product"] = "round"
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Required project/shot conflict"):\n            self.build()

if __name__ == "__main__":
    unittest.main()
