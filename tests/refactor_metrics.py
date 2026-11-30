"""Reproducible baseline/current source and media comparison; no project mutations."""
from pathlib import Path
import argparse,ast,collections,hashlib,json,re,subprocess,textwrap

def functions(text,path):
 lines=text.splitlines();result=[]
 for i,line in enumerate(lines):
  m=re.match(r'^(\s*)def\s+(\w+)\s*\(',line)
  if not m:continue
  depth=len(m[1]);stop=i+1
  while stop<len(lines):
   nxt=lines[stop]
   if nxt.strip() and not nxt.lstrip().startswith('#') and len(nxt)-len(nxt.lstrip())<=depth:break
   stop+=1
  code='\n'.join(x[depth:] if x.startswith(' '*depth) else '' for x in lines[i:stop])
  tree=ast.parse(code).body[0];body=list(tree.body)
  if body and isinstance(body[0],ast.Expr) and isinstance(body[0].value,ast.Constant) and isinstance(body[0].value.value,str):body.pop(0)
  used={x.id for x in ast.walk(tree) if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Load)}
  args=[x.arg for x in tree.args.args]
  thin=len(body)==1 and isinstance(body[0],(ast.Expr,ast.Return)) and isinstance(body[0].value,ast.Call)
  result.append(dict(file=path,line=i+1,name=m[2],thin_wrapper=thin and m[2].startswith('ns_'),unused_parameters=[p for p in args if p not in used and p!='self'],body=ast.dump(ast.Module(body=body,type_ignores=[]),include_attributes=False)))
 return result

def metrics(texts):
 fns=[f for p,s in texts.items() for f in functions(s,p)]
 defs=collections.defaultdict(list)
 for p,s in texts.items():
  for match in re.finditer(r'^default\s+([\w.]+)\s*=',s,re.M):defs[match[1]].append(p)
 groups=collections.defaultdict(list)
 for f in fns:groups[f['body']].append(f['file']+':'+f['name'])
 return dict(active_rpy=len(texts),physical_lines=sum(len(s.splitlines()) for s in texts.values()),sloc=sum(bool(l.strip()) and not l.lstrip().startswith('#') for s in texts.values() for l in s.splitlines()),functions=len(fns),production_functions=sum(not f['file'].startswith('tests/') for f in fns),thin_wrappers=sum(f['thin_wrapper'] for f in fns),wrappers=[f['file']+':'+f['name'] for f in fns if f['thin_wrapper']],duplicate_defaults={k:v for k,v in defs.items() if len(v)>1},duplicate_function_bodies=[v for v in groups.values() if len(v)>1],unused_parameters=[{k:v for k,v in f.items() if k!='body'} for f in fns if f['unused_parameters']])

def story_lines(texts):
 out=[]
 for p,s in sorted(texts.items()):
  if p.startswith('tests/'):continue
  in_label=False
  for line in s.splitlines():
   if line and not line[0].isspace() and not line.startswith('#'):in_label=line.startswith('label ')
   if in_label and re.match(r'^\s+(?:(?:[a-zA-Z_]\w*)\s+)?[uU]?[\"\']',line):out.append((p,line.strip()))
 return out

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args();root=args.root
 def git(*parts):return subprocess.check_output(['git','-C',str(root),*parts])
 baseline='b9a8758c45cde2ed62ef37cf57187cf7a3146d5d'
 names=git('ls-tree','-r','--name-only',baseline).decode('utf-8').splitlines()
 before={p:git('show',baseline+':'+p).decode('utf-8-sig') for p in names if p.endswith('.rpy')}
 after={p.relative_to(root).as_posix():p.read_text('utf-8-sig') for p in root.rglob('*.rpy')}
 extensions={'.png','.jpg','.jpeg','.webp','.ogg','.mp3','.wav','.webm','.mp4','.ttf','.otf'}
 assets=json.loads((root/'BASELINE_ASSETS.json').read_text('utf-8-sig'))['files'];media=[f for f in assets if Path(f['path']).suffix.lower() in extensions];changed=[]
 for entry in media:
  p=root/entry['path']
  if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=entry['sha256']:changed.append(entry['path'])
 current=[p for p in root.rglob('*') if p.is_file() and p.suffix.lower() in extensions and '.git' not in p.parts]
 oldstory,newstory=story_lines(before),story_lines(after)
 result=dict(baseline=metrics(before),current=metrics(after),media=dict(baseline_files=len(media),current_files=len(current),baseline_bytes=sum(x['bytes'] for x in media),current_bytes=sum(p.stat().st_size for p in current),changed=changed),story=dict(equal=oldstory==newstory,baseline_lines=len(oldstory),current_lines=len(newstory),sha256=hashlib.sha256(json.dumps(newstory,ensure_ascii=False).encode()).hexdigest()))
 args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({k:({a:b for a,b in v.items() if a not in ('unused_parameters','duplicate_function_bodies','wrappers')} if isinstance(v,dict) else v) for k,v in result.items()},ensure_ascii=False))

if __name__=='__main__':main()
