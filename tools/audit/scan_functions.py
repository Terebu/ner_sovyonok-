from pathlib import Path
import re, json, hashlib, collections, ast, textwrap, sys

ROOT = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
OUT.mkdir(exist_ok=True)
texts = {p.relative_to(ROOT).as_posix(): p.read_text(encoding='utf-8-sig') for p in sorted(ROOT.rglob('*.rpy'))}
functions = []
declarations = []
for path, text in texts.items():
    lines = text.splitlines()
    for i, line in enumerate(lines):
        d = re.match(r'^(label|screen|transform)\s+([\w.]+)', line)
        if d:
            declarations.append(dict(file=path, line=i+1, kind=d[1], name=d[2]))
        m = re.match(r'^(\s*)def\s+(\w+)\s*\(', line)
        if not m:
            continue
        depth = len(m[1]); stop = i+1
        while stop < len(lines):
            nxt = lines[stop]
            if nxt.strip() and not nxt.lstrip().startswith('#') and len(nxt)-len(nxt.lstrip()) <= depth:
                break
            stop += 1
        signature = line.strip()
        j = i
        while not signature.endswith(':') and j+1 < len(lines):
            j += 1; signature += ' ' + lines[j].strip()
        parents = []
        ceiling = depth
        for k in range(i-1, -1, -1):
            parent = re.match(r'^(\s*)(class|def)\s+(\w+)\b', lines[k])
            if parent and len(parent[1]) < ceiling:
                # Only a surrounding block may own this definition.
                indent = len(parent[1])
                if all(not x.strip() or x.lstrip().startswith('#') or len(x)-len(x.lstrip()) > indent for x in lines[k+1:i]):
                    parents.insert(0,parent[3]); ceiling = indent
        functions.append(dict(file=path,line=i+1,end=stop,name=m[2],
                              qualname='.'.join(parents+[m[2]]),signature=signature,
                              body='\n'.join(lines[i:stop])))

names = {f['name'] for f in functions}
for f in functions:
    body = f['body']
    indent=len(body.splitlines()[0])-len(body.splitlines()[0].lstrip())
    normalized='\n'.join(line[indent:] if line.startswith(' '*indent) else '' for line in body.splitlines())
    tree=ast.parse(normalized)
    free={n.id for n in ast.walk(tree) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load)} & names
    f['calls'] = sorted(free - {f['name']})
    if '.' in f['qualname']:
        owner=f['qualname'].split('.')[0]
        f['calls'] += sorted(set(owner+'.'+n.func.attr for n in ast.walk(tree)
            if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)
            and isinstance(n.func.value,ast.Name) and n.func.value.id=='self'))
    f['engine_calls'] = sorted(set(re.findall(r'\b(renpy(?:\.[\w]+)+)\s*\(',body)))
    f['store_writes'] = sorted(set(re.findall(r'store\.([\w]+)\s*=(?!=)',body)))
    f['setattr'] = bool(re.search(r'\bsetattr\s*\(',body))
    f['references'] = []
    if f['qualname'].startswith(('NsSpriteIdle.','NsAnimatedCg.')):
        token = re.compile(r'\b'+re.escape(f['qualname'].split('.')[0])+r'\s*\(') if f['name']=='__init__' else re.compile(r'\bself\.'+re.escape(f['name'])+r'\s*\(')
    else:
        token = re.compile(r'\b'+re.escape(f['name'])+r'\b')
    for path, text in texts.items():
        for i, line in enumerate(text.splitlines(),1):
            if token.search(line) and not (path == f['file'] and f['line'] <= i <= f['end']):
                f['references'].append(dict(file=path,line=i,text=line.strip()[:240]))
    f['callback'] = any(re.search(r'callbacks?|Function\(|function\s|DynamicDisplayable\(',r['text']) for r in f['references'])
    f['implicit_callers'] = ['RenPy Displayable protocol'] if f['name'] in ('render','visit','per_interact') else []

metadata = []
for path,text in texts.items():
    metadata.append(dict(file=path,lines=len(text.splitlines()),sha256=hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),
                         functions=sum(f['file']==path for f in functions),labels=sum(d['file']==path and d['kind']=='label' for d in declarations)))
data = dict(root=str(ROOT),files=metadata,functions=functions,declarations=declarations)
(OUT/'inventory.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(dict(files=len(texts),lines=sum(x['lines'] for x in metadata),functions=len(functions),
                      labels=sum(d['kind']=='label' for d in declarations),screens=sum(d['kind']=='screen' for d in declarations)),ensure_ascii=False))
for f in functions:
    print(f['file']+':'+str(f['line'])+' '+f['signature']+' references='+str(len(f['references'])))
