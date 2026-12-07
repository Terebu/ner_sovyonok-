"""Update current RenPy asset paths and local Markdown links after WebP conversion.
Historical JSON inventories retain their original source names and hashes.
Usage: python tools/update_webp_references.py --root PROJECT
"""
from pathlib import Path
import argparse,json,os,re

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--root",type=Path,required=True);args=parser.parse_args();root=args.root.resolve()
    manifest=json.loads((root/"audit/webp_conversion/manifest.json").read_text(encoding="utf-8"))
    mapping={row["source"]:row["target"] for row in manifest["files"]}
    absolute={(root/source).resolve(): (root/target).resolve() for source,target in mapping.items()}
    excluded=tuple(manifest["excluded"]);changed=[]
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:continue
        relative=path.relative_to(root).as_posix()
        if any(relative==p or relative.startswith(p+"/") for p in excluded):continue
        runtime=path.suffix==".rpy" or path.name.endswith(".rpy.source")
        markdown=path.suffix.lower()==".md"
        if not runtime and not markdown:continue
        text=path.read_text(encoding="utf-8-sig");original=text
        for source,target in mapping.items():text=text.replace(source,target)
        if relative=="ns_animated_cg.rpy":
            for source,target in mapping.items():
                if source.startswith("cg/animated/"):
                    text=text.replace(source[len("cg/animated/"):],target[len("cg/animated/"):])
        if markdown:
            # Plain local filenames and local links in old audit documentation.
            for source,target in mapping.items():
                if (root/source).parent==path.parent:text=text.replace(Path(source).name,Path(target).name)
            def link(match):
                label,target,close=match.groups();angled=target.startswith("<") and target.endswith(">")
                value=target[1:-1] if angled else target
                if re.match(r"^[a-zA-Z]+://",value):return match.group(0)
                candidate=Path(value)
                resolved=(candidate if candidate.is_absolute() else path.parent/candidate).resolve()
                if resolved not in absolute:return match.group(0)
                updated=absolute[resolved].as_posix() if candidate.is_absolute() else os.path.relpath(absolute[resolved],path.parent).replace(os.sep,"/")
                return label+("<"+updated+">" if angled else updated)+close
            text=re.sub(r"(!?\[[^\]]*\]\()([^)]*)(\))",link,text)
        if text!=original:
            path.write_text(text,encoding="utf-8",newline="\r\n");changed.append(relative)
    unresolved=[]
    for path in root.rglob("*.rpy"):
        relative=path.relative_to(root).as_posix()
        if ".git" in path.parts or any(relative.startswith(p+"/") for p in excluded):continue
        text=path.read_text(encoding="utf-8-sig")
        for source in mapping:
            if source in text:unresolved.append((relative,source))
        if relative=="ns_animated_cg.rpy":
            for source in mapping:
                if source.startswith("cg/animated/") and source[len("cg/animated/"):] in text:unresolved.append((relative,source))
    if unresolved:raise RuntimeError(("Unresolved runtime references",unresolved))
    report=dict(ok=True,changed=changed,runtime_reference_failures=0,historical_json_unchanged=True)
    (root/"audit/webp_conversion/references.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False))

if __name__=="__main__":main()
