# -*- coding: utf-8 -*-
init 54 python:
    ns_day03_background_files = {
        'ext_ns_d3_bg06_city_street_empty': ns_asset_root + 'edition_2026/backgrounds/day_03/bg06_city_street_empty.webp',
        'ext_ns_d3_bg01_forest_clear': ns_asset_root + 'edition_2026/backgrounds/day_03/bg01_forest_clear.webp',
        'ext_ns_d3_bg01_forest_gray_edge': ns_asset_root + 'edition_2026/backgrounds/day_03/bg01_forest_gray_edge.webp',
        'ext_ns_d3_bg01_forest_bypass_clear': ns_asset_root + 'edition_2026/backgrounds/day_03/bg01_forest_bypass_clear.webp',
        'ext_ns_d3_bg01_forest_bypass_closed_day': ns_asset_root + 'edition_2026/backgrounds/day_03/bg01_forest_bypass_closed_day.webp',
        'ext_ns_d3_bg02_camp_alley_night': ns_asset_root + 'edition_2026/backgrounds/day_03/bg02_camp_alley_night.webp',
        'ext_ns_d3_bg03_stage_day': ns_asset_root + 'edition_2026/backgrounds/day_03/bg03_stage_day.webp',
        'ext_ns_d3_bg03_stage_dusk': ns_asset_root + 'edition_2026/backgrounds/day_03/bg03_stage_dusk.webp',
        'ext_ns_d3_bg03_stage_night': ns_asset_root + 'edition_2026/backgrounds/day_03/bg03_stage_night.webp',
        'ext_ns_d3_bg04_workshop_awning_day': ns_asset_root + 'edition_2026/backgrounds/day_03/bg04_workshop_awning_day.webp',
        'ext_ns_d3_bg04_workshop_awning_night': ns_asset_root + 'edition_2026/backgrounds/day_03/bg04_workshop_awning_night.webp',
        'int_ns_d3_bg05_cabin_day': ns_asset_root + 'edition_2026/backgrounds/day_03/bg05_cabin_day.webp',
        'int_ns_d3_bg05_cabin_ceiling_light': ns_asset_root + 'edition_2026/backgrounds/day_03/bg05_cabin_ceiling_light.webp',
        'int_ns_d3_bg05_cabin_desk_lamp': ns_asset_root + 'edition_2026/backgrounds/day_03/bg05_cabin_desk_lamp.webp',
        'ext_ns_d3_bg07_arch_cabinet_closed': ns_asset_root + 'edition_2026/backgrounds/day_03/bg07_arch_cabinet_closed.webp',
        'ext_ns_d3_bg07_arch_cabinet_open': ns_asset_root + 'edition_2026/backgrounds/day_03/bg07_arch_cabinet_open.webp',
        'ext_ns_d3_bg07_arch_faint_light': ns_asset_root + 'edition_2026/backgrounds/day_03/bg07_arch_faint_light.webp',
        'ext_ns_d3_bg08_camp_alley_closed_night': ns_asset_root + 'edition_2026/backgrounds/day_03/bg08_camp_alley_closed_night.webp',
        'ext_ns_d3_city_machine': ns_asset_root + 'edition_2026/cg/day_03/d3cg_11_city_machine.webp',
    }
    for ns_d3_key, ns_d3_path in ns_day03_background_files.items():
        ns_v611_backgrounds[ns_d3_key] = ns_d3_key
        renpy.image("ns_d1_bg v611_" + ns_d3_key, im.Scale(ns_d3_path, config.screen_width, config.screen_height))
    ns_background_gallery_items["static"].append(('Город · пустая улица', ns_day03_background_files['ext_ns_d3_bg06_city_street_empty']))
    ns_background_gallery_items["static"].append(('Лесная тропа · без кромки', ns_day03_background_files['ext_ns_d3_bg01_forest_clear']))
    ns_background_gallery_items["static"].append(('Лесная тропа · серая кромка', ns_day03_background_files['ext_ns_d3_bg01_forest_gray_edge']))
    ns_background_gallery_items["static"].append(('Лесной обход · открыт', ns_day03_background_files['ext_ns_d3_bg01_forest_bypass_clear']))
    ns_background_gallery_items["static"].append(('Лесной обход · закрыт', ns_day03_background_files['ext_ns_d3_bg01_forest_bypass_closed_day']))
    ns_background_gallery_items["static"].append(('Лагерная аллея · ночь', ns_day03_background_files['ext_ns_d3_bg02_camp_alley_night']))
    ns_background_gallery_items["static"].append(('Эстрада · день', ns_day03_background_files['ext_ns_d3_bg03_stage_day']))
    ns_background_gallery_items["static"].append(('Эстрада · сумерки', ns_day03_background_files['ext_ns_d3_bg03_stage_dusk']))
    ns_background_gallery_items["static"].append(('Эстрада · ночь', ns_day03_background_files['ext_ns_d3_bg03_stage_night']))
    ns_background_gallery_items["static"].append(('Навес мастерской · день', ns_day03_background_files['ext_ns_d3_bg04_workshop_awning_day']))
    ns_background_gallery_items["static"].append(('Навес мастерской · ночь', ns_day03_background_files['ext_ns_d3_bg04_workshop_awning_night']))
    ns_background_gallery_items["static"].append(('Домик · утро', ns_day03_background_files['int_ns_d3_bg05_cabin_day']))
    ns_background_gallery_items["static"].append(('Домик · верхний свет', ns_day03_background_files['int_ns_d3_bg05_cabin_ceiling_light']))
    ns_background_gallery_items["static"].append(('Домик · настольная лампа', ns_day03_background_files['int_ns_d3_bg05_cabin_desk_lamp']))
    ns_background_gallery_items["static"].append(('Городская арка · шкаф закрыт', ns_day03_background_files['ext_ns_d3_bg07_arch_cabinet_closed']))
    ns_background_gallery_items["static"].append(('Городская арка · шкаф открыт', ns_day03_background_files['ext_ns_d3_bg07_arch_cabinet_open']))
    ns_background_gallery_items["static"].append(('Городская арка · слабый свет', ns_day03_background_files['ext_ns_d3_bg07_arch_faint_light']))
    ns_background_gallery_items["static"].append(('Лагерная аллея · перекрыта', ns_day03_background_files['ext_ns_d3_bg08_camp_alley_closed_night']))


# Same Lena cabin as the daytime original; no native UN night exterior exists.
# Night lighting is a standard Ren'Py image matrix, not a different building.
init 54 python:
    ns_v611_backgrounds['ext_house_of_un_night'] = 'ext_house_of_un_night'
    renpy.image('ns_d1_bg v611_ext_house_of_un_night', im.MatrixColor('images/bg/ext_house_of_un_day.jpg', im.matrix.tint(.34, .43, .64)))
