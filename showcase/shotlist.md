# Shotlist v2 — 40 секунд

Кросс-диссолв 0.5 с в начале каждой сцены. Игровые кадры — `captures/*.mp4`; движение камеры, глитч склеек и типографика — монтаж.

| Время | Сцена | Запись | Реализация |
|---|---|---|---|
| 0.0–3.2 | Терминальный запуск, ONE DEVELOPER., живая полоса меню | `menu` | `nier_menu.rpy` |
| 3.2–6.2 | CUSTOM UI: плавный наезд на меню и кнопку | `menu` | `nier_sovyonok_main_menu`, `nier_menu_glitch`, `nier_signal.rpy` |
| 6.2–8.9 | CUSTOM UI: настройки + миниатюры сохранения/загрузки | `settings`, `save_slots`, `load_slots` | `nier_interface.rpy` |
| 8.9–13.0 | GLITCH EFFECTS: заставка дня, наезд на шейдер | `day_splash` | `ns_day_intro.rpy`, `nier_text_reveal.rpy` |
| 13.0–15.4 | DYNAMIC DIALOGUES: скрытое имя | `dialogue_unknown` | `ns_name`, `ns_identity.rpy` |
| 15.4–18.3 | DYNAMIC DIALOGUES: раскрытие имени | `dialogue_named` | `ns_reveal_name("twob")` |
| 18.3–22.6 | CHARACTER EXPRESSIONS: 2B | `expressions_2b` | `ns_d1_expression` |
| 22.6–26.1 | CHARACTER EXPRESSIONS: 6O | `expressions_6o` | `ns_day1_assets.rpy` |
| 26.1–30.3 | RELATIONSHIP SYSTEM: реальный выбор (дроп музыки) | `relationship_choice` | `ns_d1_s08` в `ns_day1.rpy` |
| 30.3–32.7 | RELATIONSHIP SYSTEM: ответ зависит от `r_nines >= 1` | `relationship_response` | `ns_d1_s8a` |
| 32.7–35.2 | POWERED BY REN'PY: A2, закат | `sunset` | `ns_d1_location` / `ns_d1_shot` |
| 35.2–40.0 | Финальный титр: NieR: Sovyonok / A Technical Experiment / Студия имени меня / Work in progress | `menu` | редакционная карточка |

Клипы короче сцен (до 0.4 с) удерживают последний реальный кадр; промежуточные кадры не генерируются.
