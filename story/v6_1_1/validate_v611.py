"""Traverse authored choices and verify every possible terminal path."""
from collections import Counter, deque
import ast
import json
from pathlib import Path
import sys

path = Path(sys.argv[1])
data = json.loads(path.read_text(encoding="utf-8"))
tree = data["tree"]
initial = {k: ast.literal_eval(v) for k,v in data["defaults"].items()}
compiled = {}
max_cast = 0


def expr(source, env):
    if source not in compiled:
        compiled[source] = compile(source, "<validated scene condition>", "eval")
    return eval(compiled[source], {"__builtins__":{}}, env)


def walk(nodes, offset, state, cast, cg):
    global max_cast
    for index in range(offset,len(nodes)):
        kind,value,line=nodes[index]
        if kind in ("jump","ending"):
            yield kind,value,state,cast,cg,line
            return
        if kind == "set":
            var,source=value
            state=dict(state)
            state[var]=expr(source,state)
        elif kind == "if":
            hit=next((body for condition,body in value if not condition or expr(condition,state)),[])
            if hit:
                for action,destination,updated,actors,overlay,number in walk(hit,0,state,cast,cg):
                    if action == "continue":
                        yield from walk(nodes,index+1,updated,actors,overlay)
                    else:
                        yield action,destination,updated,actors,overlay,number
                return
        elif kind == "menu":
            for title,body in value:
                for action,destination,updated,actors,overlay,number in walk(body,0,state,cast,cg):
                    if action=="continue":
                        yield from walk(nodes,index+1,updated,actors,overlay)
                    else:
                        yield action,destination,updated,actors,overlay,number
            return
        elif kind == "bg":
            cast,cg=(),False
        elif kind == "cg":
            cg=not value.startswith("OFF ")
        elif kind == "show":
            actor=value.split()[0]
            cast=tuple(sorted(set(cast)|{actor}))
            max_cast=max(len(cast),max_cast)
        elif kind == "hide":
            cast=tuple(a for a in cast if a!=value.split()[0])
    yield "continue",None,state,cast,cg,None


queue=deque([("V3P00",initial,(),False)])
visited=set()
scenes=set()
endings=Counter()
dead=[]
transitions=0
while queue:
    name,state,cast,cg=queue.popleft()
    sig=name,tuple(sorted(state.items())),cast,cg
    if sig in visited:
        continue
    visited.add(sig)
    scenes.add(name)
    for action,target,updated,actors,overlay,line in walk(tree[name],0,state,cast,cg):
        if action=="jump":
            transitions+=1
            queue.append((target,updated,actors,overlay))
        elif action=="ending":
            endings[target.split(" | ")[0]]+=1
        else:
            dead.append((name,updated))
out={"scenes":len(tree),"reachable_scenes":len(scenes),"unreachable_scenes":sorted(set(tree)-scenes),
     "states_checked":len(visited),"reachable_transitions":transitions,"choices":data["choices"],
     "endings":sorted(endings),"maximum_cast":max_cast,"fallthroughs":dead[:5]}
print(json.dumps(out,ensure_ascii=False,indent=2))
if not dead and len(endings)==17 and len(scenes)==len(tree):
    path.with_name("v611_graph_validation.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
else:
    raise SystemExit(1)

