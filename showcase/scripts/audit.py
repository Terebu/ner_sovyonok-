"""Read every source script and check all sprite files without modifying assets."""
from pathlib import Path
import collections
import json
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
MOD=ROOT.parent

def main():
    counts=collections.Counter()
    errors=[]
    pngs=[]
    for p in MOD.rglob('*'):
        if not p.is_file() or ROOT in p.parents:
            continue
        counts[p.suffix.lower()]+=1
        if p.suffix.lower() in ('.png','.jpg','.jpeg'):
            try:
                with Image.open(p) as im:
                    im.load()
                    pngs.append(dict(path=p.relative_to(MOD).as_posix(),size=im.size,mode=im.mode))
            except Exception as exc:
                errors.append(dict(path=p.relative_to(MOD).as_posix(),error=str(exc)))
    result=dict(extension_counts=dict(counts),decoded_images=len(pngs),image_errors=errors,images=pngs)
    (ROOT/'reports'/'asset_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(extension_counts=dict(counts),decoded_images=len(pngs),image_errors=errors),ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
