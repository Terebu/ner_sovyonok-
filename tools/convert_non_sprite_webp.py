"""Offline lossless WebP migration. Runtime RenPy does not import this tool.

Usage: python tools/convert_non_sprite_webp.py convert|delete|verify --root PROJECT --backup EXTERNAL_DIRECTORY
Converts image files outside character/costume directories; preserves RGB/RGBA
pixels, alpha, dimensions and ICC/EXIF. Requires Pillow with WebP exact support.
The external backup and per-file manifest are mandatory before source removal.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import argparse,hashlib,json,shutil
from PIL import Image,features

EXCLUDED=("sp","nier_sprite_demo","edition_2026/costumes")
EXTENSIONS={".png",".jpg",".jpeg",".bmp",".tga",".gif",".tif",".tiff",".avif"}

def sha(data): return hashlib.sha256(data).hexdigest()
def excluded(relative): return any(relative==prefix or relative.startswith(prefix+"/") for prefix in EXCLUDED)
def safe(root,relative):
    p=(root/relative).resolve()
    if not p.is_relative_to(root): raise RuntimeError("Path outside project: "+str(p))
    return p

def sprite_digest(root):
    digest=hashlib.sha256();count=0;size=0
    for p in sorted(root.rglob("*")):
        if not p.is_file():continue
        relative=p.relative_to(root).as_posix()
        if excluded(relative) and p.suffix.lower() in EXTENSIONS|{".webp"}:
            digest.update(relative.encode("utf-8"));digest.update(hashlib.sha256(p.read_bytes()).digest());count+=1;size+=p.stat().st_size
    return dict(count=count,bytes=size,sha256=digest.hexdigest())

def pixels(path):
    with Image.open(path) as image:
        image.load();rgba=image.convert("RGBA")
        return image.size,sha(rgba.tobytes()),sha(rgba.getchannel("A").tobytes())

def convert_one(root,backup,source):
    relative=source.relative_to(root).as_posix();target=source.with_suffix(".webp")
    if target.exists():raise RuntimeError("Existing destination: "+str(target))
    if source.suffix.lower()==".png":
        with source.open("rb") as header_file:header=header_file.read(29)
        if header[:8]==b"\x89PNG\r\n\x1a\n" and header[24]>8:
            raise RuntimeError("WebP cannot preserve a 16-bit PNG source: "+relative)
    original=backup/relative;original.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(source,original)
    source_sha=sha(source.read_bytes())
    if sha(original.read_bytes())!=source_sha:raise RuntimeError("Backup mismatch: "+relative)
    with Image.open(source) as image:
        if getattr(image,"n_frames",1)!=1:raise RuntimeError("Multi-frame source requires separate handling: "+relative)
        if image.mode not in ("RGB","RGBA"):raise RuntimeError("Unsupported pixel mode: "+relative)
        image.load();mode=image.mode;size=image.size
        rgba=image.convert("RGBA");pixel_sha=sha(rgba.tobytes());alpha=rgba.getchannel("A");alpha_sha=sha(alpha.tobytes());alpha_range=alpha.getextrema()
        metadata={key:image.info[key] for key in ("icc_profile","exif","xmp") if image.info.get(key)}
        temporary=target.with_name(target.name+".conversion_tmp")
        image.save(temporary,format="WEBP",lossless=True,quality=100,method=6,exact=True,**metadata)
    if pixels(temporary)!=(size,pixel_sha,alpha_sha):
        temporary.unlink(missing_ok=True);raise RuntimeError("Decoded pixels/alpha differ: "+relative)
    temporary.replace(target)
    return dict(source=relative,target=target.relative_to(root).as_posix(),mode=mode,width=size[0],height=size[1],source_bytes=source.stat().st_size,target_bytes=target.stat().st_size,source_sha256=source_sha,target_sha256=sha(target.read_bytes()),rgba_sha256=pixel_sha,alpha_sha256=alpha_sha,alpha_range=alpha_range)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("phase",choices=("convert","delete","verify"));parser.add_argument("--root",type=Path,required=True);parser.add_argument("--backup",type=Path,required=True);parser.add_argument("--workers",type=int,default=4);args=parser.parse_args()
    root=args.root.resolve();backup=args.backup.resolve();report=root/"audit/webp_conversion/manifest.json"
    if backup.is_relative_to(root):raise RuntimeError("Backup must be outside the mod")
    if args.phase=="convert":
        if report.exists():raise RuntimeError("Migration manifest already exists")
        if not features.check("webp"):raise RuntimeError("WebP unavailable")
        sources=[p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts and p.suffix.lower() in EXTENSIONS and not excluded(p.relative_to(root).as_posix())]
        targets=[str(p.with_suffix(".webp")).casefold() for p in sources]
        if len(set(targets))!=len(targets) or any(p.with_suffix(".webp").exists() for p in sources):raise RuntimeError("Destination collision")
        sprites=sprite_digest(root);rows=[];backup.mkdir(parents=True,exist_ok=True)
        print(json.dumps(dict(start=True,count=len(sources),sprites=sprites)),flush=True)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures=[pool.submit(convert_one,root,backup,p) for p in sources]
            for i,future in enumerate(as_completed(futures),1):
                rows.append(future.result())
                if i%20==0:print(json.dumps(dict(converted=i,total=len(sources))),flush=True)
        rows.sort(key=lambda row:row["source"])
        data=dict(version="ART.WEBP.1",backup=str(backup),excluded=list(EXCLUDED),sprite_digest=sprites,settings=dict(lossless=True,quality=100,method=6,exact=True),files=rows,sources_deleted=False)
        report.parent.mkdir(parents=True,exist_ok=True);report.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps(dict(ok=True,count=len(rows),before=sum(row["source_bytes"] for row in rows),after=sum(row["target_bytes"] for row in rows))),flush=True)
        return
    data=json.loads(report.read_text(encoding="utf-8"))
    if data["backup"]!=str(backup):raise RuntimeError("Wrong external backup")
    if sprite_digest(root)!=data["sprite_digest"]:raise RuntimeError("Sprite resources changed")
    # Validate the entire batch before deleting any source.
    for row in data["files"]:
        source=safe(root,row["source"]);target=safe(root,row["target"])
        if sha(target.read_bytes())!=row["target_sha256"]:raise RuntimeError("Destination modified: "+str(target))
        if pixels(target)!=((row["width"],row["height"]),row["rgba_sha256"],row["alpha_sha256"]):raise RuntimeError("Pixel verification failed: "+str(target))
        if args.phase=="delete":
            if sha(source.read_bytes())!=row["source_sha256"] or sha((backup/row["source"]).read_bytes())!=row["source_sha256"]:raise RuntimeError("Source/backup changed")
    if args.phase=="delete":
        for row in data["files"]:safe(root,row["source"]).unlink()
        data["sources_deleted"]=True;report.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    remaining=[str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and ".git" not in p.parts and p.suffix.lower() in EXTENSIONS and not excluded(p.relative_to(root).as_posix())]
    if remaining:raise RuntimeError(("Non-sprite originals remain",remaining))
    print(json.dumps(dict(ok=True,verified=len(data["files"]),sprites_unchanged=True,originals_remaining=0)),flush=True)

if __name__=="__main__":main()
