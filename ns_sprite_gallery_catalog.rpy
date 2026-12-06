# -*- coding: utf-8 -*-
init 53 python:
    ns_gallery_costume_keys = {"2b":"twob", "9s":"nines", "a2":"a2", "6o":"sixo", "21o":"twentyone", "commander_white":"white", "devola":"devola", "popola":"popola"}
    ns_gallery_costume_catalog = {}
    for who, outfit, pose, emotion in ns_edition_costumes:
        ns_gallery_costume_catalog.setdefault((who, outfit), {}).setdefault(pose, []).append(emotion)
    for key, poses in list(ns_gallery_costume_catalog.items()):
        ns_gallery_costume_catalog[key] = tuple((pose, tuple(sorted(emotions, key=lambda e:(e != "neutral", e)))) for pose,emotions in sorted(poses.items(), key=lambda p:(p[0] != "idle", p[0])))
    ns_gallery_original_cast = (("el","Электроник"),("sh","Шурик"),("dv","Алиса"),("us","Ульяна"),("sl","Славя"),("mi","Мику"),("un","Лена"),("mt","Ольга Дмитриевна"))
    ns_gallery_original_images = {}
    for tag, title in ns_gallery_original_cast:
        images = [attrs for attrs in (tuple(name.split()) for name in renpy.list_images()) if len(attrs)==3 and attrs[0]==tag and attrs[-1] in ("pioneer", "pioneer2")]
        ns_gallery_original_images["original_"+tag] = tuple((" / ".join(attrs[1:]), " ".join(attrs)) for attrs in sorted(images, key=lambda attrs:(attrs[1] != "normal", attrs)))
    ns_sprite_characters += tuple(("original_"+tag,title) for tag,title in ns_gallery_original_cast)
