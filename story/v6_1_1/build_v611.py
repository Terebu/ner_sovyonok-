"""Compile the supplied v6.1.1 director's manuscript into native Ren'Py."""
from __future__ import annotations
import ast
import json
import re
import argparse
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
SPEAKERS = dict(zip(("СЕМЁН", "2B", "9S", "A2", "БЕЛАЯ", "6O", "21O", "ДЕВОЛА", "ПОПОЛА",
                     "МАШИНА", "???", "ГОЛОС", "ГОЛОС ЗА ДВЕРЬЮ"),
                    ("semyon", "twob", "nines", "a2", "white", "sixo", "twentyone", "devola", "popola",
                     "v611_machine", "v33_unknown", "v611_voice", "v611_door_voice")))
SPEAKER = re.compile(r"^("+"|".join(re.escape(x) for x in SPEAKERS)+r"):\s*")
REVEALS = {175:"twob", 340:"white", 410:"nines", 525:"a2", 530:"sixo", 631:"twentyone", 684:"devola", 685:"popola"}
DAYS = {1:"Знакомство", 2:"Сближение", 3:"Перелом", 4:"Принятие", 5:"Лето продолжается"}
VAR = r"v\d+_[a-z0-9_]+"


def doc_text(el):
    return "".join((t.text or "") if t.tag == W+"t" else " " if t.tag in (W+"br", W+"tab") else ""
                   for t in el.iter()).strip()


def document(path):
    with ZipFile(path) as z:
        body = ET.fromstring(z.read("word/document.xml")).find(W+"body")
    table = body.find(W+"tbl")
    manifest = {}
    for row in table.findall(W+"tr"):
        cols = [doc_text(c) for c in row.findall(W+"tc")]
        if len(cols) == 4 and re.fullmatch(r"[A-Z][A-Z0-9_]+", cols[0]):
            manifest[cols[0]] = (int(re.search(r"День (\d+)", cols[1])[1]), cols[3])
    scenes = {}
    current = None
    skip = 0
    for i, el in enumerate(body.findall(W+"p")):
        t = doc_text(el)
        if not t:
            continue
        if re.match(r"^Часть [IVX]+\.", t):
            current = None
            continue
        heading = re.match(r"^([A-Z][A-Z0-9_]+) [—–-] (.+)$", t)
        if heading and heading[1] in manifest:
            current = heading[1]
            assert current not in scenes
            scenes[current] = []
            skip = 1
        elif current is not None:
            if skip:
                assert re.search(r"День \d+\s+·\s+Глава ", t), (i,t)
                skip = 0
            else:
                scenes[current].append((i, t))
    assert set(scenes) == set(manifest) and len(scenes) == 157
    return manifest, scenes


def token(i, text):
    speaker = SPEAKER.match(text)
    body = text[speaker.end():] if speaker else text
    marked = body.strip(chr(96)).strip()
    if re.fullmatch(r"\?\s*CHOICE\s+\w+", marked) or marked == "[CHOICE]":
        return "menu", None, i
    if marked.startswith("- "):
        return "option", marked[2:], i
    if marked in ("?END", "[END]"):
        return "end", None, i
    if marked.startswith("[") and marked.endswith("]"):
        cmd, _, args = marked[1:-1].partition(" ")
        if cmd == "OPTION":
            if args.startswith('"') and args.endswith('"'):
                args = args[1:-1]
            return "option", args, i
        assert cmd in {"BG","AMB","MUSIC","SFX","SHOW","HIDE","CG","SET","IF","ELIF","ELSE","JUMP","ENDING"}, (i,text)
        return cmd.lower(), args, i
    if speaker:
        return "say", (SPEAKERS[speaker[1]], body), i
    if text.startswith("~ "):
        return "thought", text[2:], i
    return "say", (None, text), i


def expression(value):
    value = re.sub(r"\bAND\b", "and", value)
    value = re.sub(r"\btrue\b", "True", value)
    value = re.sub(r"\bfalse\b", "False", value)
    tree = ast.parse(value, mode="eval")
    allowed = (ast.Expression, ast.Name, ast.Load, ast.Constant, ast.Compare, ast.Eq, ast.GtE,
               ast.BoolOp, ast.And, ast.BinOp, ast.Add)
    for node in ast.walk(tree):
        assert isinstance(node, allowed), value
        if isinstance(node, ast.Name):
            assert re.fullmatch(VAR, node.id), value
    return value


def parse(tokens, pos=0, ends=()):
    items = []
    while pos < len(tokens):
        kind, value, line = tokens[pos]
        if kind in ends:
            break
        pos += 1
        if kind in ("if", "menu"):
            branches = []
            current = (kind, value, line)
            while True:
                if kind == "menu" and current[0] == "menu":
                    current = tokens[pos]
                    assert current[0] == "option", current
                    pos += 1
                cond = expression(current[1]) if current[0] in ("if","elif") else current[1]
                body, pos = parse(tokens, pos, ("option","end") if kind == "menu" else ("elif","else","end"))
                assert pos < len(tokens), current
                branches.append((cond, body))
                current = tokens[pos]
                pos += 1
                if current[0] == "end":
                    break
            items.append((kind, branches, line))
        else:
            assert kind not in ("option","end","else","elif"), (kind,value,line)
            if kind == "set":
                key, value = value.split(" = ",1)
                assert re.fullmatch(VAR,key), (line,key)
                value = (key,expression(value))
            items.append((kind,value,line))
    return items, pos


def quote(value):
    return json.dumps(value.replace("[","[[").replace("{","{{"),ensure_ascii=False)


QUOTE_PAIRS = {"«": "»", "„": "“", "“": "”", '"': '"'}
ABBREVIATIONS = {"г", "ул", "им", "рис", "стр", "тов", "др", "см", "напр", "т", "е"}


def pieces(value):
    """Split prose without breaking the contents of a quotation."""
    value = " ".join(value.split())
    quotes = []
    start = index = 0
    result = []
    while index < len(value):
        ch = value[index]
        if quotes and ch == quotes[-1]:
            quotes.pop()
        elif ch in QUOTE_PAIRS:
            quotes.append(QUOTE_PAIRS[ch])
        elif ch in ".!?…":
            end = index + 1
            while end < len(value) and value[end] in ".!?…":
                end += 1
            trailing = list(quotes)
            while end < len(value) and trailing and value[end] == trailing[-1]:
                trailing.pop()
                end += 1
            rest = value[end:].lstrip()
            word = re.search(r"([А-Яа-яЁёA-Za-z]+)$", value[:index])
            abbreviation = ch == "." and end == index + 1 and word and (
                word[1].lower() in ABBREVIATIONS or
                (len(word[1]) == 1 and word[1].isupper()))
            if (not trailing and end < len(value) and value[end].isspace() and rest
                    and not abbreviation and not rest.startswith(("—", "–", ",", ";", ":"))
                    and not rest[0].islower()):
                result.append(value[start:end].strip())
                start = end
            index = end
            quotes = trailing
            continue
        index += 1
    if value[start:].strip():
        result.append(value[start:].strip())
    return result


def generate(manifest, scenes):
    tree = {name:parse([token(i,t) for i,t in rows])[0] for name,rows in scenes.items()}
    seen = {"bg":set(),"amb":set(),"music":set(),"cg":set(),"sfx":set(),"show":set(),"ending":set()}
    assigned = {}
    choice_count = 0
    jumps = set()
    def emit(nodes, out, depth):
        nonlocal choice_count
        def put(text):
            out.append("    "*depth+text)
        for kind,value,line in nodes:
            if kind == "menu":
                choice_count += 1
                put("menu:")
                for option,body in value:
                    put("    "+quote(option)+":")
                    emit(body,out,depth+2)
            elif kind == "if":
                for index,(cond,body) in enumerate(value):
                    put(("if " if index == 0 else "elif ")+cond+":" if cond else "else:")
                    if body:
                        emit(body,out,depth+1)
                    else:
                        put("    pass")
            elif kind in ("say","thought"):
                who, text = value if kind == "say" else (None, value)
                if line == 26:
                    put("$ ns_v611_reveal_opening()")
                explicit = REVEALS.get(line)
                if explicit:
                    put("$ ns_reveal_name("+repr(explicit)+")")
                for part in pieces(text):
                    put(("ns_"+who+" " if who else "")+quote(part))
            elif kind == "set":
                key, expr = value
                default = "False" if expr in ("True","False") else "0" if expr.isdigit() or expr.startswith(key+" +") else '"none"'
                assert assigned.get(key,default) == default, (line,key)
                assigned[key] = default
                put("$ "+key+" = "+expr)
            elif kind == "jump":
                jumps.add(value)
                put("jump ns611_"+value)
            else:
                cue, _, spec = value.partition(" | ")
                if kind in seen:
                    seen[kind].add(cue)
                if kind == "ending":
                    put("$ ns_v611_ending = "+repr(cue))
                    put("jump ns_v611_end")
                elif kind == "show":
                    person,mood,slot = cue.split()
                    put("$ ns_v33_show(%r, %r, %r)" % (person,mood,slot[1:]))
                elif kind == "hide":
                    put("$ ns_v33_hide(%r)" % cue)
                elif kind in ("bg","music","cg"):
                    put("$ ns_v611_%s(%r, %r)" % (kind,cue,spec))
                else:
                    put("$ ns_v611_%s(%r)" % (kind,cue))

    story=[]
    for name,nodes in tree.items():
        day,title=manifest[name]
        story += ["", "label ns611_"+name+":"]
        story += [f"    $ ns_v611_scene = {name!r}", f"    $ save_name = {quote('6.1.1 · '+title)}"]
        if day:
            story += [f"    if ns_v33_day != {day}:",
                      f"        $ ns_v33_day = {day}",
                      f"        call ns_day_intro({day}, {quote(DAYS[day])}) from ns611_intro_{name}",
                      "        show screen ns_v33_clock"]
        story += ["    window auto"]
        emit(nodes,story,1)
        story += ["    jump ns_v611_invalid_exit"]
    assert jumps<=set(tree),jumps-set(tree)
    old={"v22_dev_intent","v22_dev_outcome","v22_dev_view","v2_b2_fix","v2_b2_intent","v2_b2_outcome",
         "v2_n9_attend","v2_n9_intent","v2_n9_outcome","v3_a2_talk","v3_a2_walk","v3_d1","v3_intent","v3_list_fix",
         "v3_o21_fix","v3_o6_plan","v3_outcome","v3_pop_play","v3_route","v3_sisters_help","v3_white_plan"}
    header=["# -*- coding: utf-8 -*-","# Generated from the v6.1.1 source DOCX.",
            "default ns_v611_scene = ''","default ns_v611_ending = ''","default ns_v611_first_bg = False"]
    header += ["default "+k+" = "+v for k,v in sorted(assigned.items()) if k not in old]
    header += ["","label ns_v611_start:", "    $ nier_enter_interface()", "    window hide",
               "    scene black","    with None","    $ ns_reset_day1()","    $ ns_v33_reset()",
               "    $ ns_v611_first_bg = True","    $ ns_v611_ending = ''"]
    header += ["    $ "+k+" = "+v for k,v in sorted(assigned.items())]
    header += ["    jump ns611_V3P00",""]
    return "\n".join(header+story)+"\n", tree, assigned, choice_count, {k:sorted(v) for k,v in seen.items()}


if __name__ == "__main__":
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("source", type=Path)
    args.add_argument("output", type=Path)
    ns=args.parse_args()
    manifest,scenes=document(ns.source)
    story,tree,defaults,choices,cues=generate(manifest,scenes)
    ns.output.mkdir(parents=True,exist_ok=True)
    (ns.output/"ns_v611_story.rpy").write_text(story,encoding="utf-8")
    (ns.output/"v611_scene_data.json").write_text(json.dumps({"tree":tree,"defaults":defaults,"choices":choices,"cues":cues},ensure_ascii=False),encoding="utf-8")
    print(len(tree), "scenes;", choices,"choices;",len(cues["ending"]),"endings")
