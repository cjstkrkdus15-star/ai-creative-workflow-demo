"""Deterministic prompt assembly with historical module versions."""
import argparse, hashlib, json, re, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path): return json.loads(path.read_text(encoding="utf-8"))
def require(value,label):
    if not isinstance(value,str) or not value.strip(): raise ValueError("Empty "+label)
    return value
def module_paths(config,name):
    raw=config["modules"][name]
    if isinstance(raw,str): return {"M001":raw}
    if isinstance(raw,dict) and "versions" in raw: return raw["versions"]
    if isinstance(raw,dict) and "path" in raw: return {raw.get("version","M001"):raw["path"]}
    raise ValueError("Invalid module mapping "+name)
def resolve_module(root,config,name,version):
    paths=module_paths(config,name)
    if version not in paths: raise ValueError(f"Missing module version {name} {version}")
    path=(root/paths[version]).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file(): raise ValueError(f"Missing module file {name} {version}")
    return path
def assemble(root,project,cut,kind,modules=(),version=None):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",project): raise ValueError("Invalid project")
    if not re.fullmatch(r"CUT\d{2}",cut) or kind not in ("image","video"): raise ValueError("Invalid cut/type")
    base=root/"projects"/project; require((base/"BRIEF.md").read_text(encoding="utf-8"),"brief")
    config=load(base/"project.json"); shot=load(base/"shots"/cut/"shot.json"); folder=base/"shots"/cut/kind; prompts={}
    for path in sorted(folder.glob("*.json")):
        data=load(path); pattern="C"+cut[-2:]+"-"+("IMG" if kind=="image" else "VID")+r"-P\d{3}"
        if not re.fullmatch(pattern,data.get("id","")) or path.stem!=data["id"]: raise ValueError("Filename/ID mismatch")
        if data["project"]!=project or data["cut"]!=cut: raise ValueError("Project/cut mismatch")
        for key in ("prompt","author_ai","model","change_reason","review_status","generation_status"): require(data.get(key),key)
        prompts[data["id"]]=(data,path)
    if not prompts: raise ValueError("Missing prompt")
    chosen=version or max(prompts)
    if chosen not in prompts: raise ValueError("Unknown version")
    data,path=prompts[chosen]; declared={x["name"]:x["version"] for x in data.get("common_modules",[])}
    names=list(dict.fromkeys(config["fixed_modules"]+[kind]+list(modules))); pieces=[]; applied=[]; sources=[base/"BRIEF.md",base/"project.json",base/"shots"/cut/"shot.json",path]; constraints={}
    for name in names:
        if name not in declared: raise ValueError(f"Prompt {chosen} missing module declaration {name}")
        source=resolve_module(root,config,name,declared[name]); module=load(source)
        if kind not in module["targets"]: raise ValueError("Incompatible module "+name)
        pieces.append(require(module["text"],"module")); applied.append({"name":name,"version":declared[name],"status":module["status"]}); sources.append(source)
        for key,value in module.get("constraints",{}).items():
            if key in constraints and constraints[key]!=value: raise ValueError(f"Required constraint conflict {key}: {constraints[key]} != {value}")
            constraints[key]=value
    for key,value in shot.get("constraints",{}).items():
        if key in constraints and constraints[key]!=value: raise ValueError(f"Required project/shot conflict {key}: {constraints[key]} != {value}")
    try: commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=root,text=True,stderr=subprocess.DEVNULL).strip()
    except (OSError,subprocess.CalledProcessError): commit="unavailable"
    result={"id":chosen,"prompt":"\n\n".join(pieces+[data["prompt"]]),"modules":applied,"module_order":[x["name"] for x in applied],"git_commit":commit,"review_status":"pending","generation_status":"unverified","warnings":["자연어 의미적 모순과 시각적 품질은 GPT·Claude 및 사용자의 검수가 필요합니다."],"sources":[{"path":str(p.relative_to(root)),"sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources]}
    result["claude_request"]="AGENTS.md와 CLAUDE.md, docs/NAMING_RULES.md를 참고하여 독립 검수하세요.\n대상 "+chosen+"\n실제 결과 미확인 상태에서 성공 판정을 하지 마세요.\n\n"+result["prompt"]
    return result
def new_version(root,project,cut,kind,author,model,reason,module_policy="same"):
    current=assemble(root,project,cut,kind); folder=root/"projects"/project/"shots"/cut/kind; data=load(folder/(current["id"]+".json")); n=int(data["id"][-3:])+1
    data.update(id=data["id"][:-3]+f"{n:03d}",previous_version=data["id"],author_ai=require(author,"author"),model=require(model,"model"),change_reason=require(reason,"reason"),review_status="pending",generation_status="unverified")
    if module_policy=="latest":
        config=load(root/"projects"/project/"project.json"); data["common_modules"]=[{"name":name,"version":sorted(module_paths(config,name))[-1]} for name in list(config["fixed_modules"])+[kind]]
    with (folder/(data["id"]+".json")).open("x",encoding="utf-8") as out: json.dump(data,out,ensure_ascii=False,indent=2)
    return data["id"]
def main():
    p=argparse.ArgumentParser(); p.add_argument("command",choices=["build","check","new-version"]); p.add_argument("--project",default="demo-product-ad"); p.add_argument("--cut",default="CUT01"); p.add_argument("--type",choices=["image","video"],default="image"); p.add_argument("--version"); p.add_argument("--output",default="artifacts"); p.add_argument("--author"); p.add_argument("--model"); p.add_argument("--reason"); p.add_argument("--module-policy",choices=["same","latest"],default="same"); a=p.parse_args()
    try:
        if a.command=="new-version": print(new_version(ROOT,a.project,a.cut,a.type,a.author,a.model,a.reason,a.module_policy)); return
        result=assemble(ROOT,a.project,a.cut,a.type,version=a.version)
        if a.command=="build":
            o=Path(a.output); o.mkdir(parents=True,exist_ok=True)
            for name,value in {"prompt.txt":result["prompt"],"claude-request.txt":result["claude_request"],"manifest.json":json.dumps(result,ensure_ascii=False,indent=2)}.items():(o/name).write_text(value,encoding="utf-8")
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (ValueError,OSError,KeyError) as e: p.exit(1,str(e)+"\n")
if __name__=="__main__": main()
