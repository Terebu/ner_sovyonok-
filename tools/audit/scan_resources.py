from pathlib import Path
import ast,re,struct,zlib,pickle,json,collections,sys
from PIL import Image
ROOT=Path(sys.argv[1]).resolve()
GAME=ROOT.parent.parent
OUT=Path(sys.argv[2]).resolve()

def literal(name,path):
    text=path.read_text(encoding='utf-8-sig')
    m=re.search(r'^\s*'+re.escape(name)+r'\s*=\s*',text,re.M)
    if not m: raise ValueError(name)
    lines=text[m.end():].splitlines()
    for n in range(1,len(lines)+1):
        try:return ast.literal_eval('\n'.join(lines[:n]))
        except (SyntaxError,ValueError):pass
    raise ValueError(name)

archive=GAME/'archive.rpa'
with archive.open('rb') as f:
    header=f.readline().decode('ascii').split()
    f.seek(int(header[1],16))
    entries=pickle.loads(zlib.decompress(f.read()),encoding='utf-8',errors='replace')
archive_names={k.decode('utf-8') if isinstance(k,bytes) else k for k in entries}
def loadable(path):return (GAME/path).is_file() or path in archive_names

assets=ROOT/'ns_v611_assets.rpy'
bgs=literal('ns_v611_backgrounds',assets)
evening=literal('ns_evening_background_files',assets)
rows=[];registrations=collections.defaultdict(list)
for key,value in bgs.items():registrations[value].append(('original','images/bg/'+value+'.jpg'))
for key,path in evening.items():
    bgs.setdefault(key,key)
    registrations[bgs[key]].append(('evening',path))
for key,target in bgs.items():
    path=registrations[target][-1][1]
    rows.append(dict(key=key,target=target,effective_path=path,loadable=loadable(path)))
usage=[]
for p in sorted((ROOT/'days').rglob('*.rpy')):
    for i,line in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1):
        m=re.search(r'ns_v611_bg\([\'"]([^\'"]+)[\'"]\s*,\s*[\'"]([^\'"]+)[\'"]',line)
        if m:usage.append(dict(file=p.relative_to(ROOT).as_posix(),line=i,key=m[1],mode=m[2]))

cg=literal('ns_cg_layer_data',ROOT/'ns_animated_cg.rpy')
cgrows=[]
for number,data in cg.items():
    paths=set()
    def walk(x):
        if isinstance(x,str) and x.endswith(('.png','.webp')):paths.add(x)
        elif isinstance(x,(list,tuple)):
            for child in x:walk(child)
    walk(data)
    pixels=0;size=0;missing=[]
    for name in paths:
        path=ROOT/'cg/animated'/name
        if not path.is_file():missing.append(name);continue
        with Image.open(path) as im:pixels+=im.width*im.height
        size+=path.stat().st_size
    cgrows.append(dict(number=number,images=len(paths),decoded_rgba_mib=round(pixels*4/2**20,2),
                       disk_mib=round(size/2**20,2),missing=missing))
data=dict(backgrounds=rows,background_usage=usage,
          overwritten_tags={k:v for k,v in registrations.items() if len(set(p for _,p in v))>1},
          cg=cgrows,archive_files=len(archive_names))
(OUT/'resources.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print('Archive entries',len(archive_names),'background keys',len(rows),'missing',sum(not r['loadable'] for r in rows))
print('Overwritten tags',data['overwritten_tags'])
print('Current BG modes',dict(collections.Counter(r['mode'] for r in usage)))
print('Seam',next(r for r in rows if r['key']=='bg_x_path_seam'))
print('CG decoded MiB range',min(r['decoded_rgba_mib'] for r in cgrows),max(r['decoded_rgba_mib'] for r in cgrows),'all',round(sum(r['decoded_rgba_mib'] for r in cgrows),2))
print('CG missing',sum(len(r['missing']) for r in cgrows))
