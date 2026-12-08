from pathlib import Path
import json,re,collections,sys
root=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
data=json.loads((out/'inventory.json').read_text(encoding='utf-8'))
labels={};edges=[];names={f['name'] for f in data['functions']}
for file in data['files']:
    path=file['file'];lines=(root/path).read_text(encoding='utf-8-sig').splitlines()
    starts=[i for i,line in enumerate(lines) if line and not line[0].isspace() and not line.startswith('#')]
    for k,i in enumerate(starts):
        match=re.match(r'label (\w+)',lines[i])
        if not match:continue
        stop=starts[k+1] if k+1<len(starts) else len(lines)
        body='\n'.join(lines[i:stop])
        labels[match[1]]=dict(file=path,line=i+1,
            targets=re.findall(r'^\s*(?:jump|call)\s+(?!screen\b|expression\b)(\w+)',body,re.M),
            functions=sorted(set(re.findall(r'(?<![\w.])(\w+)\s*\(',body)) & names))
seen=set();pending=['nier_sovyonok_menu']
while pending:
    name=pending.pop()
    if name in seen or name not in labels:continue
    seen.add(name);pending.extend(labels[name]['targets'])
for name,value in labels.items():
    edges.extend([name,target] for target in value['targets'])
plans=json.loads((root/'tests/rc4_choice_paths.json').read_text(encoding='utf-8'))
result=dict(labels=labels,reachable_labels=sorted(seen),edges=edges,
    current_scene_coverage=sorted({scene for plan in plans for scene in plan['scenes']}),
    individual_routes=sorted({plan['state']['v3_d1'] for plan in plans}),
    modes=dict(collections.Counter(row['mode'] for row in json.loads((out/'resources.json').read_text(encoding='utf-8'))['background_usage'])))
(out/'call_graph.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('Reachable static labels:',len(seen),'test scene coverage:',len(result['current_scene_coverage']))
