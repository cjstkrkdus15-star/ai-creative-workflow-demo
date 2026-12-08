"""Prompt assembly using Python standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def require(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Empty " + label)
    return value

def assemble(root, project, cut, kind, modules=(), version=None):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", project):
        raise ValueError("Invalid project")
    if not re.fullmatch(r"CUT\d{2}", cut) or kind not in ("image", "video"):
        raise ValueError("Invalid cut/type")
    base = root / "projects" / project
    require((base / "BRIEF.md").read_text(encoding="utf-8"), "brief")
    config = load(base / "project.json")
    shot = load(base / "shots" / cut / "shot.json")
    folder = base / "shots" / cut / kind
    prompts = {}
    for path in sorted(folder.glob("*.json")):
        data = load(path)
        pattern = "C" + cut[-2:] + "-" + ("IMG" if kind == "image" else "VID") + r"-P\d{3}"
        if not re.fullmatch(pattern, data.get("id", "")) or path.stem != data["id"]:
            raise ValueError("Filename/ID mismatch")
        if data["id"] in prompts:
            raise ValueError("Duplicate version")
        if data["project"] != project or data["cut"] != cut:
            raise ValueError("Project/cut mismatch")
        for key in ("prompt", "author_ai", "model", "change_reason", "review_status", "generation_status"):
            require(data.get(key), key)
        prompts[data["id"]] = (data, path)
    if not prompts:
        raise ValueError("Missing prompt")
    chosen = version or max(prompts)
    if chosen not in prompts:
        raise ValueError("Unknown version")
    data, path = prompts[chosen]
    sources = [base / "BRIEF.md", base / "project.json", base / "shots" / cut / "shot.json", path]
    pieces, applied, warnings, constraints = [], [], [], {}
    for name in dict.fromkeys(config["fixed_modules"] + [kind] + list(modules)):
        if name not in config["modules"]:
            raise ValueError("Unknown module " + name)
        source = (root / config["modules"][name]).resolve()
        if not source.is_relative_to(root.resolve()):
            raise ValueError("Invalid module path")
        module = load(source)
        if kind not in module["targets"]:
            raise ValueError("Incompatible module " + name)
        require(module["conditions"], "module conditions")
        pieces.append(require(module["text"], "module"))
        applied.append({"name": name, "version": module["version"], "status": module["status"]})
        for key, value in module.get("constraints", {}).items():
            if key in constraints and constraints[key] != value:
                warnings.append("Module conflict " + key)
            constraints[key] = value
        sources.append(source)
    for key, value in shot.get("constraints", {}).items():
        if key in constraints and constraints[key] != value:
            warnings.append("Project/shot conflict " + key)
    pieces.append(data["prompt"])
    try:
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        commit = "unavailable"
    result = {"id": chosen, "prompt": "\n\n".join(pieces), "modules": applied,
              "git_commit": commit, "review_status": "pending", "generation_status": "unverified",
              "warnings": warnings + ["의미적 모순 및 시각적 품질은 AI·사용자 검수가 필요합니다."],
              "sources": [{"path": str(p.relative_to(root)), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources]}
    declared = {item["name"]: item["version"] for item in data["common_modules"]}
    for module in applied:
        if module["name"] in config["fixed_modules"] + [kind] and declared.get(module["name"]) != module["version"]:
            raise ValueError("Declared module version mismatch")
    for entry in (root / "prompt-library").rglob("*.json"):
        item = load(entry)
        if item.get("outcome") == "success":
            if not item.get("verified") or not item.get("generation_record") or not item.get("evidence"):
                raise ValueError("Success library requires generation evidence")
            evidence = (root / item["generation_record"]).resolve()
            if not evidence.is_relative_to(root.resolve()):
                raise ValueError("Invalid evidence path")
            record = load(evidence)
            if not record.get("verified") or not record.get("result_url") or not record.get("actual_prompt"):
                raise ValueError("Unverified generation evidence")
    result["claude_request"] = ("AGENTS.md와 CLAUDE.md, docs/NAMING_RULES.md를 참고하여 독립 검수하세요.\n"
        + "대상 " + chosen + "\n검수 ID " + chosen + "-CLAUDE-R001"
        + "\n장점, 누락·모순, 수정 문장, 이유, 개선 영문 전문, 실제 생성 검증 항목을 한국어로 설명하세요."
        + "\n실제 결과 미확인 상태에서 성공 판정을 하지 마세요.\n\n" + result["prompt"])
    return result

def new_version(root, project, cut, kind, author, model, reason):
    result = assemble(root, project, cut, kind)
    folder = root / "projects" / project / "shots" / cut / kind
    data = load(folder / (result["id"] + ".json"))
    number = int(data["id"][-3:]) + 1
    if number > 999:
        raise ValueError("Version limit")
    previous = data["id"]
    data.update(id=previous[:-3] + f"{number:03d}", previous_version=previous,
                author_ai=require(author, "author"), model=require(model, "model"),
                change_reason=require(reason, "reason"), review_status="pending", generation_status="unverified")
    with (folder / (data["id"] + ".json")).open("x", encoding="utf-8") as output:
        json.dump(data, output, ensure_ascii=False, indent=2)
    return data["id"]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["build", "check", "new-version"])
    parser.add_argument("--project", default="demo-product-ad")
    parser.add_argument("--cut", default="CUT01")
    parser.add_argument("--type", choices=["image", "video"], default="image")
    parser.add_argument("--modules", nargs="*", default=[])
    parser.add_argument("--version")
    parser.add_argument("--output", default="artifacts")
    parser.add_argument("--author")
    parser.add_argument("--model")
    parser.add_argument("--reason")
    args = parser.parse_args()
    try:
        if args.command == "new-version":
            print(new_version(ROOT, args.project, args.cut, args.type, args.author, args.model, args.reason))
            return
        result = assemble(ROOT, args.project, args.cut, args.type, args.modules, args.version)
        if args.command == "build":
            output = Path(args.output)
            output.mkdir(parents=True, exist_ok=True)
            for name, value in {"prompt.txt": result["prompt"], "claude-request.txt": result["claude_request"],
                                "manifest.json": json.dumps(result, ensure_ascii=False, indent=2)}.items():
                (output / name).write_text(value, encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError) as error:
        parser.exit(1, str(error) + "\n")

if __name__ == "__main__":
    main()
