# -*- coding: utf-8 -*-
"""Build the revised native Ren'Py story from the retained DOCX, with audited speakers."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import json,re
ROOT=Path(__file__).resolve().parents[1]
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with ZipFile(ROOT/'story/revision_source.docx') as z: doc=ET.fromstring(z.read('word/document.xml'))
rows=[''.join(t.text or '' for t in p.findall('.//w:t',NS)).strip() for p in doc.findall('w:body/w:p',NS)]
# Explicit assignments: every other spoken line belongs to Semyon. Paragraph
# numbers are zero-based DOCX body paragraphs, retained in the coverage report.
NPC={
 'olga_previous':'15 19 21 24 29',
 'twob':'''77 81 83 85 87 89 92 94 96 99 102 104 106 109 111 118 120 122 124 126 128
 139 151 153 172 174 187 232 242 254 256 261 264 266 268
 383 385 388 392 396 401 403 405 409 413 417 419 421 426 428 431 439 445 447 450
 506 508 510 513 623 625 627 638 640 715
 729 731 733 735 739 741 743 745 750 752 757 759 761 764 767 992
 1037 1039 1042 1046 1051 1053 1055 1061 1226 1228 1285 1288''',
 'sixo':'''142 145 148 425 427 430 433 436 438 441 648 651 654 657 660
 823 825 827 830 834 838 840 842 844 848 854 857
 1107 1109 1112 1116 1119 1124 1197 1201 1209
 1246 1250 1255 1258 1300 1302''',
 'pioneer':'143',
 'devola':'''156 158 164 166 168 173 176 179
 901 905 910 914 916 919 923 926 936 942 951 955
 1160 1165 1167 1171 1174 1178 1182 1184 1313''',
 'popola':'157 160 165 171 180 902 907 913 918 924 935 943 949 957 1161 1170 1181 1316',
 'white':'''186 198 200 202 204 206 208 210 212 218 220 222 225 228 231 234 236 238 241
 548 552 556 559 562 564 566 568 571 575 579
 969 974 976 979 981 983 985 987 989 991
 1207 1211 1214 1220 1233 1326 1329 1331 1336 1340 1343 1346''',
 'nines':'''274 276 279 282 288 292 296 303 318 321 326 331 335 337 345 351 355 360 363 368
 377 460 463 544 614 616 619 682 685 688 691 697 700 703 705 708 712 718
 1002 1006 1012 1022 1027 1265 1278 1281 1355 1360 1363 1372 1374''',
 'a2':'''470 472 475 477 479 482 484 489 492 494 497 500 502 507 509 511 516 519 524 528 530 532 535
 631 633 777 779 782 784 790 792 794 799 804 806 808 811 815 971 975 980 982
 1071 1073 1077 1081 1084 1086 1092 1094 1097 1099 1218 1222 1293 1295''',
 'twentyone':'585 587 589 595 598 601 869 872 879 885 887 889 891 893 977 1133 1135 1138 1144 1148 1151 1153 1307 1309'
}
speakers={}
for who,nums in NPC.items():
 for n in map(int,nums.split()):
  if n in speakers:raise ValueError(('duplicate speaker',n))
  if not rows[n].startswith('—'):raise ValueError(('not dialogue',n,rows[n]))
  speakers[n]=who
# Literary author tags become stage/narrative text rather than spoken speech.
# Their actual lines remain intact in the retained source and audit.
rewrites={331:'— Мы пользуемся обозначениями из кружка. У меня S — значит Сканер. Я люблю разбираться в схемах, вот и приклеилось.',
582:'Библиотека находилась там же, где и всегда. За столом сидела светловолосая девушка и что-то записывала в журнал.'}
ALIASES={'2B':'twob','9S':'nines','A2':'a2','Белая':'white','6O':'sixo','21O':'twentyone','Девола':'devola','Попола':'popola'}
BGS={'bus_interior_day':'bus','camp_gate_day':'gate','square_day':'square','admin_exterior_day':'admin_out','admin_interior_day':'admin',
'path_day':'path','cabin_exterior_day':'cabin_out','cabin_interior_day':'cabin','library_interior_day':'library',
'dining_exterior_day':'dining_out','dining_interior_day':'dining','radio_interior_day':'radio','sports_ground_day':'sports',
'music_interior_day':'music','medical_interior_day':'medical','square_evening':'sunset','stage_evening':'sunset',
'cabin_interior_night':'cabin_night','cabin_interior_night_dark':'cabin_dark'}
# Use the supplied emotions' nearest existing asset; no nonexistent PNGs.
MOODS={'normal':'neutral','serious':'strict','angry':'annoyed','sad':'thoughtful','shy':'blush','laugh':'laugh'}
POSITIONS={'center':.5,'left':.25,'right':.75,'cleft':.33,'cright':.67}
SOUNDS={'горн':'sound/sfx/dinner_horn_processed.ogg','порыв ветра':'sound/ambiences/cold_wind_loop.ogg',
'громкий треск динамика':'sound/sfx/radio_squelch_1.ogg','свист микрофона':'sound/sfx/radio_squelch_1.ogg'}
# Keep the restrained OST schedule already used by the mod (not a new track
# at every scene). All scene sound beds and the menu's reduced gain survive.
old=(ROOT/'ns_day1.rpy').read_text(encoding='utf-8')
audio={}
for m in re.finditer(r'label (ns_d1_\w+):\n(.*?)(?=\nlabel |\Z)',old,re.S):
 a=re.search(r'\$ ns_d1_audio\(([^\n]+)\)',m.group(2))
 if a:audio[m.group(1)]=a.group(1)
audio['ns_d1_s01']='None, "ambiences/day_countryside_ambience", interior=True'
covered={};audit=[]
def q(t):return json.dumps(t,ensure_ascii=False)
def put(out,s,depth=1):out.append('    '*depth+s)
def split_boxes(t):
 t=re.sub(r'\s+',' ',t).strip()
 # Split on sentence boundaries, then words only for an exceptionally long
 # single sentence. Preserve all prose and punctuation, including the ending.
 units=re.split(r'(?<=[.!?…])\s+(?=[А-ЯЁA-Z0-9«])',t)
 result=[]
 for unit in units:
  while len(unit)>155:
   cut=unit.rfind(' ',0,156)
   if cut<1:cut=155
   result.append(unit[:cut]);unit=unit[cut:].lstrip()
  if unit:result.append(unit)
 return result

def speech(n):
 t=rewrites.get(n,rows[n])
 if not t.startswith('—'):return None,t
 parts=t[2:].split(' — ')
 author_tags={15,81,150,156,157,162,168,171,172,173,180,186,225,275,292,
              400,406,516,658,660,697,705,718,731,806,889,908,913,914,919,
              935,940,944,946,952,957,977,1027,1086,1088,1167,1178,1182,
              1209,1218,1220,1258}
 if n in author_tags:
  if len(parts)>2:
   t=parts[0]+' '+' — '.join(parts[2:])
   t=re.sub(r',\s+(?=[А-ЯЁA-Z])','. ',t)
  else:t=parts[0]
  t=re.sub(r',\s*$','.',t)
 else:t=t[2:]
 return speakers.get(n,'semyon'),t

REACTIONS = {81: 'neutral', 118: 'neutral', 139: 'neutral', 172: 'neutral', 174: 'neutral', 187: 'neutral', 232: 'neutral', 242: 'neutral', 254: 'neutral', 256: 'neutral', 261: 'neutral', 268: 'neutral', 383: 'neutral', 392: 'neutral', 401: 'neutral', 405: 'neutral', 417: 'neutral', 426: 'neutral', 445: 'neutral', 506: 'neutral', 508: 'neutral', 513: 'neutral', 623: 'neutral', 627: 'neutral', 638: 'neutral', 715: 'neutral', 733: 'neutral', 735: 'neutral', 741: 'neutral', 743: 'neutral', 752: 'neutral', 759: 'neutral', 767: 'neutral', 992: 'neutral', 1037: 'neutral', 1042: 'neutral', 1051: 'neutral', 109: 'thoughtful', 153: 'thoughtful', 266: 'thoughtful', 396: 'thoughtful', 419: 'thoughtful', 447: 'thoughtful', 625: 'thoughtful', 731: 'thoughtful', 739: 'thoughtful', 745: 'thoughtful', 757: 'thoughtful', 1039: 'thoughtful', 1285: 'thoughtful', 126: 'strict', 403: 'strict', 439: 'strict', 764: 'strict', 1226: 'strict', 388: 'surprised', 409: 'surprised', 750: 'surprised', 1055: 'surprised', 421: 'smile', 450: 'smile', 1053: 'smile', 1228: 'smile', 1288: 'smile', 761: 'blush', 1061: 'blush', 164: 'thoughtful', 168: 'thoughtful', 165: 'annoyed', 166: 'smile', 173: 'smile', 176: 'laugh', 179: 'laugh', 180: 'annoyed', 318: 'smile', 321: 'neutral', 331: 'thoughtful', 335: 'blush', 345: 'smile', 351: 'blush', 355: 'surprised', 360: 'laugh', 363: 'neutral', 368: 'laugh', 436: 'surprised', 438: 'laugh', 441: 'surprised', 542: 'neutral', 544: 'annoyed', 568: 'neutral', 589: 'neutral', 595: 'surprised', 598: 'neutral', 697: 'thoughtful', 700: 'surprised', 703: 'laugh', 705: 'blush', 712: 'smile', 718: 'thoughtful', 784: 'annoyed', 799: 'thoughtful', 804: 'soft_smile', 806: 'neutral', 815: 'soft_smile', 830: 'thoughtful', 838: 'smile', 840: 'neutral', 844: 'thoughtful', 848: 'surprised', 854: 'laugh', 857: 'laugh', 879: 'surprised', 885: 'neutral', 887: 'thoughtful', 889: 'smile', 891: 'strict', 893: 'neutral', 901: 'laugh', 905: 'thoughtful', 910: 'laugh', 914: 'smile', 916: 'thoughtful', 919: 'laugh', 923: 'thoughtful', 926: 'thoughtful', 936: 'laugh', 942: 'laugh', 951: 'thoughtful', 955: 'thoughtful', 957: 'surprised', 1002: 'smile', 1006: 'laugh', 1012: 'blush', 1022: 'laugh', 1027: 'blush', 1046: 'annoyed', 1092: 'soft_smile', 1094: 'neutral', 1097: 'angry', 1099: 'angry', 1109: 'laugh', 1116: 'surprised', 1119: 'laugh', 1124: 'smile', 1144: 'surprised', 1148: 'thoughtful', 1151: 'smile', 1153: 'neutral', 1167: 'thoughtful', 1170: 'annoyed', 1171: 'laugh', 1174: 'laugh', 1178: 'smile', 1181: 'smile', 1182: 'thoughtful', 1184: 'laugh', 1207: 'strict', 1211: 'thoughtful', 1214: 'neutral', 1218: 'laugh', 1220: 'annoyed', 1222: 'smile', 1233: 'smile', 1278: 'laugh', 1281: 'smile', 1293: 'smile', 1295: 'soft_smile', 1300: 'laugh', 1302: 'thoughtful', 1307: 'strict', 1309: 'smile', 1313: 'thoughtful', 1316: 'blush', 1326: 'neutral', 1329: 'thoughtful', 1331: 'smile', 1336: 'neutral', 1340: 'surprised', 1343: 'thoughtful', 1346: 'smile', 1355: 'thoughtful', 1360: 'smile', 1363: 'neutral', 1374: 'blush'}

def emit_say(out,n,depth):
 who,t=speech(n)
 if n==156:
  put(out,'$ ns_revision_stage([("emotion", "twob", "neutral")])',depth)
 if n in REACTIONS and who in ALIASES.values():
  put(out,'$ ns_revision_stage([("emotion", '+q(who)+', '+q(REACTIONS[n])+')])',depth)
 for part in split_boxes(t):
  if part[:1].islower():part=part[0].upper()+part[1:]
  # Escape Ren'Py substitution/control delimiters in literal manuscript prose.
  part=part.replace('[','[[').replace('{','{{')
  put(out,('ns_'+who+' ' if who else '')+q(part),depth)
  audit.append({'paragraph':n,'speaker':who,'text':part})
 covered[n]='dialogue' if who else 'narration'

def expr(t):return t.replace(' на входе','').replace(' и ',' and ')

def command(out,n,token,depth):
 if token.startswith('КОДЕКС:'):return
 if token.startswith('ФОН '):
  key=BGS[token[4:]]
  put(out,'$ ns_revision_stage([('+q('bg')+', '+q(key)+')])',depth);return
 if token.startswith('ИМЯ '):
  who=ALIASES[token[4:]];put(out,'$ ns_reveal_name('+q(who)+')',depth)
  if who in ('a2','sixo','twentyone'):put(out,'$ met_'+who+' = True',depth)
  return
 if token.startswith('СКРЫТЬ '):
  put(out,'$ ns_revision_stage([("hide", '+q(ALIASES[token[7:]])+')])',depth);return
 if token=='ЗАТЕМНЕНИЕ':
  put(out,'window hide',depth);put(out,'scene black with Dissolve(0.5)',depth);put(out,'window show',depth);return
 if token.startswith('МУЗЫКА '):
  if token[7:] in ('стихает','стоп'):put(out,'stop music fadeout 0.8',depth)
  elif n==415:pass # Quiet remainder of the work scene, as in the existing OST schedule.
  return
 if token.startswith('ЗВУК '):
  path=SOUNDS.get(token[5:])
  if path:put(out,'play sound '+q(path)+' volume ns_bus_effect_gain',depth)
  return
 for name,who in ALIASES.items():
  m=re.match(r'(?:ПОКАЗ )?'+re.escape(name)+r'(?: уже на экране)?:\s*(\w+)(?:,\s*(\w+))?$',token)
  if m:
   mood=MOODS.get(m[1],m[1]);pos=POSITIONS.get(m[2])
   if who=='twob' and m[1]=='serious':mood='neutral'
   if who=='a2' and m[1]=='angry':mood='angry'
   if who=='sixo' and m[1]=='sad':mood='annoyed' 
   put(out,'$ ns_revision_stage([("show", '+q(who)+', '+q(mood)+', '+repr(pos)+')])',depth)
   if n==411:put(out,'$ renpy.pause(0.7, hard=True)',depth)
   return
 raise ValueError(('Unknown staging token',n,token))

sections=[]
for i,t in enumerate(rows):
 m=re.match(r'ID (ns_d1_\w+) \|',t)
 if m:sections.append((m[1],i+1,rows[i-1]))
def batch_stage(lines):
 result=[]
 for line in lines:
  m=re.match(r'( +)\$ ns_revision_stage\(\[(.*)\]\)$',line)
  prev=re.match(r'( +)\$ ns_revision_stage\(\[(.*)\]\)$',result[-1]) if result else None
  if m and prev and m[1]==prev[1]:
   result[-1]=m[1]+'$ ns_revision_stage(['+prev[2]+', '+m[2]+'])'
  else:result.append(line)
 return result

# Main entry remains compatible with all previous jumps.
out=['# -*- coding: utf-8 -*-','# Generated from story/revision_source.docx by story/build_revision.py.',
'label ns_scene_1:','    $ ns_reset_day1()','    $ nier_enter_interface()',
'    call ns_day_intro(1, "Слава человечеству и котлетам")','    show screen ns_day1_clock','    jump ns_d1_s01','']
for ix,(label,start,title) in enumerate(sections):
 end=sections[ix+1][1]-2 if ix+1<len(sections) else 1381
 out+=['', '# '+title, 'label '+label+':']
 put(out,'$ ns_d1_scene_name = '+q(title));put(out,'$ save_name = '+q('День 1 · '+title))
 time=re.search(r'\| (\d\d:\d\d)',rows[start-1]);
 if time:put(out,'$ ns_d1_time = '+q(time[1]))
 if label in audio:put(out,'$ ns_d1_audio('+audio[label]+')')
 put(out,'window show')
 depth=1;variant=None
 for n in range(start,end):
  t=rows[n]
  if not t:continue
  if t.startswith(('Глава ','День ','ID ','Сцена ')):covered[n]='heading';continue
  if t.startswith('Начисление:'):
   covered[n]='state and transition'
   if n!=962:
    before=t.split('Переход')[0]
    for score in re.findall(r'r_\w+\s*\+=\s*\d+',before):put(out,'$ '+score)
   state=re.search(r'Состояние: (.*?)(?:\. Переход|$)',t)
   if state:
    for assignment in state[1].rstrip('.').split(';'):put(out,'$ '+assignment.strip())
   if label=='ns_d1_s09':
    put(out,'$ ns_d1_time = "15:10"');put(out,'jump expression ns_d1_work_labels[lunch_d1]')
   elif label=='ns_d1_s05':pass
   elif label=='ns_d1_s08':pass
   else:
    dest=('ns_d1_after' if label=='ns_d1_s13' else 'ns_d1_s07' if label.startswith('ns_d1_s6') else 'ns_d1_s09' if label.startswith('ns_d1_s8') else 'ns_d1_s10' if label.startswith('ns_d1_s9') else 'ns_d1_s%02d'%(int(label[-2:])+1))
    put(out,'jump '+dest)
   continue
  if t.startswith('«') and '→' in t:covered[n]='menu caption';continue
  if t.startswith('['):
   covered[n]='staging'
   for token in re.findall(r'\[([^\]]*)\]',t):
    if token.startswith('ЕСЛИ '):put(out,'if '+expr(token[5:])+':');depth=2
    elif token.startswith('ИНАЧЕ ЕСЛИ '):put(out,'elif '+expr(token[len("ИНАЧЕ ЕСЛИ "):])+':');depth=2
    elif token=='ИНАЧЕ':put(out,'else:');depth=2
    elif token.startswith('ОБЩЕЕ'):
     if variant:
      for v in {'Обеим':['devola','popola'],'Деволе':['devola'],'Пополе':['popola']}[variant]:put(out,'$ r_'+v+' += 1',3)
      variant=None
     depth=1
    elif token.startswith('ВАРИАНТ '):
     if variant:
      for v in {'Обеим':['devola','popola'],'Деволе':['devola'],'Пополе':['popola']}[variant]:put(out,'$ r_'+v+' += 1',3)
     variant={932:'Обеим',939:'Деволе',945:'Пополе'}[n]
     put(out,q(variant)+':',2);depth=3
    elif token.startswith('МЕНЮ '):
     if n==305:
      put(out,'menu:');put(out,q('Чем заняться до обеда?'),2)
      for caption,dest in [('Остаться с Найсом','s6a'),('Найти 2B и предложить помощь','s6b'),('Прогуляться самостоятельно','s6c'),('Вернуться к Белой с вопросами','s6d')]:
       put(out,q(caption)+':',2);put(out,'jump ns_d1_'+dest,3)
     elif n==670:
      put(out,'$ ns_lunch_a2_caption = "К A2" if met_a2 else "К девушке у окна"')
      put(out,'$ ns_lunch_21o_caption = "К 21O" if met_twentyone else "К девушке с книгой"')
      put(out,'menu:');put(out,q('К кому подсесть?'),2)
      for caption,dest in [('К Найсу','s8a'),('К 2B','s8b'),('[ns_lunch_a2_caption]','s8c'),('К 6O','s8d'),('[ns_lunch_21o_caption]','s8e'),('К Деволе и Пополе','s8f')]:
       put(out,q(caption)+':',2);put(out,'jump ns_d1_'+dest,3)
     elif n==928:put(out,'menu:');put(out,q('Кому ответить?'),2)
    else:command(out,n,token,depth)
   continue
  if n==997:put(out,'$ ns_d1_time = "14:15"',depth)
  if n==1228:put(out,'$ renpy.pause(0.45, hard=True)',depth)
  # The manuscript shows 2B immediately after her first line; expose her
  # silhouette before speaking so the visual follows the voice naturally.
  if n==77:put(out,'$ ns_revision_stage([("show", "twob", "neutral", 0.5)])',depth)
  emit_say(out,n,depth)
 out.append('')
# Existing end hook remains unchanged; no unwritten day 2 is invented.
after=old[old.index('label ns_d1_after:'):]
out.append(after)
(ROOT/'ns_day1.rpy').write_text('\n'.join(batch_stage(out)),encoding='utf-8')
# Prologue: reuse overlays, native OST, quiet audio, and the stable after hook.
p=ROOT/'ns_prologue.rpy';oldp=p.read_text(encoding='utf-8')
prefix=oldp[:oldp.index('label ns_prologue:')]
if 'image ns_olga surprised' not in prefix:
 block=prefix[prefix.index('image ns_olga previous'):prefix.index('transform ns_olga_at_gate')]
 prefix += '\n'+block.replace('image ns_olga previous','image ns_olga surprised').replace('mt_2_angry.png','mt_2_shocked.png')+'\n'

pro=['label ns_prologue:','    $ nier_enter_interface()','    window hide','    play nier_intro ns_ui_start','    scene black with Dissolve(0.8)',
'    play music ns_music_memories fadein 2.0 volume ns_music_gain','    scene ns_bg bus_stop_evening with Dissolve(1.0)',
'    show screen ns_prologue_credits','    play ambience "sound/ambiences/ext_road_evening.ogg" fadein 1.5 volume ns_ambience_gain','    play nier_crowd ns_pioneer_chatter fadein 2.0 volume 0.16','    window show']
for n in range(9,40):
 t=rows[n]
 if t.startswith('['):
  covered[n]='prologue staging'
  if n==16:pro.append('    show ns_olga previous at ns_olga_at_gate with Dissolve(0.4)')
  if n==26:pro.append('    show ns_olga surprised at ns_olga_at_gate with Dissolve(0.25)')
  if n==28:pro.append('    show ns_olga previous at ns_olga_at_gate with Dissolve(0.25)')
  if n==31:pro+=['    hide ns_olga with Dissolve(0.3)','    play music ns_music_farewell fadeout 1.5 fadein 2.0 volume ns_music_gain','    scene ns_bg bus_inside_evening with Dissolve(0.8)','    stop ambience fadeout 0.8','    play nier_crowd ns_pioneer_chatter fadeout 0.5 fadein 0.8 volume 0.22']
  if n==35:pro+=['    play sound "sound/sfx/bus_out.ogg" volume ns_bus_effect_gain','    show ns_bg bus_inside_evening at ns_bus_departure','    stop nier_crowd fadeout 3.0', '    play ambience "sound/sfx/bus_loop.ogg" fadeout 1.0 fadein 1.5 volume ns_ambience_gain']
  if n==39:pro+=['    window hide','    hide screen ns_prologue_credits','    stop sound fadeout 1.0','    stop nier_crowd fadeout 1.0','    stop music fadeout 3.0','    stop ambience fadeout 3.0','    scene black with Dissolve(2.5)','    jump ns_prologue_after']
 else:emit_say(pro,n,1)
p.write_text(prefix+'\n'.join(pro)+'\n\n'+oldp[oldp.index('label ns_prologue_after:'):],encoding='utf-8')
# Author notes are reference material, never displayed as narration.
for n in list(range(0,9))+list(range(1381,len(rows))):covered[n]='document metadata'
missing=[(i,t) for i,t in enumerate(rows) if 9<=i<1381 and t and i not in covered and not t.startswith(('ID ','Сцена ','Глава ','День ','Начисление:'))]
if missing:raise ValueError(('Unclassified source paragraphs',missing))
(ROOT/'story/revision_coverage.json').write_text(json.dumps({'source':'revision_source.docx','paragraphs':len(rows),'dialogue_boxes':len(audit),'scenes':[v[0] for v in sections],'coverage':covered,'say':audit},ensure_ascii=False,indent=2),encoding='utf-8')
print('Built revision:',len(sections),'scenes,',len(audit),'dialogue boxes; all story paragraphs covered')
