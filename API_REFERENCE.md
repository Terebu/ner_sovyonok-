# API мода NieR: Совёнок — RC4.3

Ren’Py 7.4.11.2266, Python 2.7. Справочник актуальной реализации, 30.11.2026. Художественные материалы и реплики сохранены. Начинайте со стандартных команд; функции ниже нужны для калибровки записей, составного окружения, автоматической расстановки и анимации многослойных CG. Отдельного универсального диспетчера нет.

## Обычная сцена средствами Ren’Py

```renpy
label example_scene:
    scene black with Dissolve(2.5)
    scene ns_d1_bg v611_ext_camp_entrance_day with Dissolve(.75)
    show ns_d1_twob v33_idle_neutral at ns_middle(.5) with Dissolve(.55)
    ns_semyon "Пример реплики."
    hide ns_d1_twob with Dissolve(.55)
    play sound ns_ui_click
    stop sound fadeout .3
    menu:
        "Пойти дальше":
            jump example_next
        "Подождать":
            return
```

Это пример, не новая сцена мода. Имена Character выбираются из `ns_day1_assets.rpy`/`ns_v33_runtime.rpy`; сюжет лежит в `days`. `scene`, `show`, `hide`, `with`, ATL, `menu`, `jump`, `call`, `return`, FileSave/FileLoad и rollback остаются штатными. Native-команды звука не обходят вторую копию playback-состояния — такой копии больше нет.

При обычном статическом показе native-команд достаточно. Если нужны автоматическое удаление прежнего состава, акустика помещения, массовая расстановка или возврат от старого полноэкранного CG, используйте соответствующие функции ниже. Native `scene` сам по себе не сообщает акустической политике имя новой комнаты.

## Где находятся ресурсы

| Данные | Файл |
|---|---|
| Фоны и соответствия ключей | `ns_v611_assets.rpy`, `ns_evening_backgrounds.rpy` |
| Ключи окружения, эффектов и их калибровка | `ns_v611_assets.rpy` |
| OST, распределение по сценам, авторы и лицензии | `ns_v611_ost.rpy` |
| Статические позы и Character | `ns_day1_assets.rpy`, `ns_v33_runtime.rpy` |
| Анимированные позы | `nier_sprite_demo/game/ns_sprite_anim/images.rpy` |
| Привязка поз к сюжетным image-tag | `ns_sprite_integration.rpy` |
| CG и их слои | `ns_animated_cg.rpy` |

Для формируемых путей используется `ns_asset_root` из `ns_platform.rpy`. Статические пути и оригинальные `images/bg/...` разрешает loader Ren’Py; дополнительного сканера при показе нет. Используйте `/`, точный регистр и относительный к `game` путь. Не помещайте в runtime пути Downloads/Temp/Windows-диски.

## Звук

Все перечисленные функции возвращают `None`. Громкости — конечные числа от 0 до 1; времена — конечные неотрицательные секунды. Булевы значения не являются громкостями. Неверные параметры/несуществующие записи дают понятный `ValueError`. Диапазон 0…1 соответствует native каналам и калибровке; для усиления исходного файла нужен отдельный пересмотр калибровки, а не скрытый лимитер.

### ns_play_ambience

```python
ns_play_ambience(cue, volume=1.0, fadein=.9, fadeout=None,
                 loop=True, restart=False, crowd_volume=None)
```

`cue`: ключ каталога, путь относительно game или `"STOP"`. `volume`: уровень этой записи поверх библиотечной калибровки. `fadein`: нарастание; `fadeout=None` означает .85 с при замене и .45 с для STOP. `loop`: повтор; `restart=False` сохраняет позицию уже текущей записи. `crowd_volume`: отдельный уровень голосов при составном автобусном окружении; None следует уровню записи при запуске стоянки, а в уже звучащем салоне сохраняет голоса.

Побочные эффекты: меняет native каналы `ambience` и при необходимости `nier_crowd`. Стоянка `ns_amb_departure` запускает природу и пионеров; `ns_amb_bus` сохраняет тихие голоса только для салона с пионерами. В пустом салоне и других местах голоса останавливаются. STOP останавливает оба слоя. Внешние источники в `int_` получают коэффициент .08; локальный фон столовой/библиотеки/медпункта дополнительно не приглушается.

```renpy
$ ns_play_ambience("ns_amb_departure", volume=.60, crowd_volume=.25)
$ ns_background("int_bus_people_sunset")
$ ns_play_ambience("ns_amb_bus", volume=.30)
$ ns_play_ambience("STOP", fadeout=1.0)
```

### ns_play_music

```python
ns_play_music(cue, direction=None, volume=1.0, fadein=None,
              fadeout=None, loop=False, restart=False)
```

`cue`: музыкальное намерение из OST-каталога, путь или STOP. Каталог выбирает утверждённый Purrple Cat для текущей сцены. `volume` — уровень записи; `loop=False` оставляет паузы после композиции. `restart=True` явно повторяет запись. `direction` сохранён для прежних строк `"fadein 2"`/`"fadeout 2"`; новым сценам предпочтительны именованные параметры. Явный fadein/fadeout имеет приоритет над direction. По умолчанию fadein .6 с; fadeout 1.5 с при обычной смене, .45 с для dev_ и .6 с для STOP.

Побочные эффекты: канал music и маркер музыкального намерения. Завершившийся однократный underscore не начинает заново тот же трек без нового намерения/`restart=True`. Маркер не является копией проигрывателя. Cold_Porcelain в меню остаётся отдельной native-командой и не заменяется сценическим OST.

```renpy
$ ns_play_music("my_daily_life", volume=.7, fadein=2.0, loop=True)
$ ns_play_music("STOP", fadeout=1.5)
$ ns_play_music("my_daily_life", loop=True, restart=True)
```

### ns_play_sound

```python
ns_play_sound(cue, volume=1.0, fadein=0, fadeout=0,
              loop=False, restart=True)
```

Ключ эффекта, относительный путь или STOP. Остальные параметры имеют тот же смысл; по умолчанию эффект запускается заново и не зацикливается. Побочный эффект — native канал sound. Для одного обычного эффекта достаточно native-команды; словари сохраняют калибровку:

```renpy
$ ns_play_sound("sfx_knock_door7_polite", volume=.25)
play sound ns_sound_files['sfx_knock_door7_polite'] noloop volume (ns_sound_gains['sfx_knock_door7_polite'] * .25)
```

### Уровень канала, остановка, пауза

| Функция | Параметры и действие |
|---|---|
| `ns_set_volume(channel, volume, delay=.4)` | Логический фейдер канала music/ambience/sound/nier_crowd. Сохраняется при смене записи, save/load и rollback. Не меняет библиотечную калибровку и пользовательский микшер. |
| `ns_stop_audio(channel, fadeout=.5)` | Любой зарегистрированный канал. Native stop; для music также очищает музыкальное намерение. |
| `ns_pause_audio(channel, paused=True)` | Четыре управляемых канала; native pause/resume без потери позиции. |
| `ns_restore_audio()` | Служебный after-load: однократно переносит фейдеры RC4.2, восстанавливает только сохранённые native loop-контексты и паузу. В сценарии не вызывать после каждой реплики. |
| `ns_day_silence()` | Перед заставками останавливает существующие music/ambience/sound/audio/voice/nier_crowd/nier_intro/nier_menu_video с fadeout .55 с и очищает музыкальное намерение. |

Итоговый уровень: исходная запись × калибровка × volume записи × фейдер канала × акустика источника × микшер игрока. Автоматического нормализатора, меняющего громкость на каждой реплике, нет.

```renpy
$ ns_set_volume("ambience", .5, delay=2.0)
$ ns_pause_audio("music")
$ ns_pause_audio("music", paused=False)
stop ambience fadeout 1.0
play sound ns_ui_click
queue sound ns_ui_confirm
```

Прямой native stop остаётся остановкой после загрузки; старый словарь его не отменяет. Native `renpy.music.set_volume` меняет технический уровень secondary_volume. В управляемом канале автоматическая акустика может затем применить логический фейдер; для устойчивого сценарного изменения используйте `ns_set_volume`, для отдельной native записи — `play ... volume`.

Для плавного ухода в ноль используйте ns_set_volume(channel, 0, delay=...). Изменение volume текущей записи на ноль применяется сразу.

Особенность 7.4.11: изменение относительного уровня уже текущей записи без её перезапуска изолировано внутри `_ns_play_track` через native MusicContext/queue. Это единственный version-specific bridge; собственной очереди нет. При восстановлении loop начинается с начала записи; произвольная native очередь подчиняется ограничениям самого Ren’Py 7.4.11.

## Фоны и переходы

```python
ns_background(key, transition=Dissolve(.75), keep_cast=False)
ns_reveal_opening()
```

`key`: существующий ключ фона. `transition`: настоящий объект Ren’Py или None для мгновенного показа. `keep_cast=False`: убрать прежних персонажей; True сохраняет реальные ATL и zorder. Неизвестный фон — ValueError. Возвращает None. Меняет native сцену, текущую локацию акустики и намерение автоматической постановки. Legacy полноэкранный CG при смене фона прекращается.

Первое открытие пролога специально разделено на установку картинки и `ns_reveal_opening()` с Dissolve(.76), как в утверждённой постановке. В обычных сценах действуют переданные переходы. Строки `cut/fade/dissolve` принимаются только для совместимости; новые сцены используют объекты.

```renpy
$ ns_background("ext_camp_entrance_day", transition=Dissolve(1.0))
$ ns_background("ext_clubs_day", transition=Fade(.5, .2, .5))
$ ns_background("int_clubs_male_day", transition=None)
scene black with Dissolve(2.5)
```

`ns_room_ambience(location)` — служебное применение акустики к текущему внешнему источнику, None в результате. Обычно вызывается из ns_background; не запускает новую запись. Обычная сценарная смена локации должна также обновить текущую локацию, а не только показать картинку поверх прежней сцены.

## Персонажи и ATL

```python
ns_show(person, emotion="neutral", position=.5, at=None, zorder=None,
         transition=Dissolve(.55), auto_layout=True)
ns_hide(person, transition=Dissolve(.55))
ns_stage(operations, transition=Dissolve(.55), auto_layout=True)
```

Возвращают None. `person`: twob/nines/a2/white/sixo/twentyone/devola/popola; ns_show/ns_hide также понимают 2b/9s/6o/21o и прежние b2/n9/o6/o21. `emotion`: существующий атрибут, например `idle_neutral`; префикс v33_ при необходимости добавляется. Неподдержанная эмоция/персонаж — ValueError.

`position`: доля ширины или left/center/right. При auto_layout=True задаёт порядок; конечные слоты распределяются для всего состава. Для точной авторской позиции передайте `at` или auto_layout=False. `at`: native ATL/Transform либо их список. `zorder`: native порядок; None не навязывает новый. Ручной ATL фиксируется и сохраняется при смене эмоции и keep_cast. Функции сверяются с фактическими native тегами: native hide не воскрешает актёра при следующем показе другого.

```renpy
$ ns_show("2b", "idle_neutral")
$ ns_show("9s", "idle_neutral", at=ns_middle(.72), zorder=4)
$ ns_show("2b", "idle_neutral", at=Transform(xpos=.25, xanchor=.5, ypos=ns_scale(75), zoom=ns_scale(.92)))
$ ns_hide("9s", transition=Dissolve(.8))
```

`ns_far(pos=.5)`, `ns_middle(pos=.5)`, `ns_close(pos=.5)` — native ATL-пресеты, не диспетчеры. По умолчанию используется middle: ноги могут выходить за экран. Для 4+ автоматический состав получает безопасный уменьшенный масштаб; для 1–3 сохранены исходные слоты и крупность. Авторский ATL имеет приоритет.

`ns_stage` нужен только для единого перехода нескольких изменений. Operations — список кортежей, канонические имена и точные атрибуты:

```renpy
$ ns_stage([("show", "twob", "v33_idle_neutral", .2), ("show", "nines", "v33_idle_neutral", .8)], transition=Dissolve(.8))
$ ns_stage([("hide", "twob"), ("hide", "nines")], transition=Dissolve(.8))
```

Операция `("bg", image_attributes, keep_cast)` предназначена для внутренней пакетной расстановки и не обновляет всю политику локации; сценаристу для фона удобнее ns_background. Массив состава хранит намерение расстановки и отложенный возврат старых CG; он не заменяет native scene list.

## CG

```python
ns_cg(number=None, transition=Dissolve(.65), quality=None)
NsAnimatedCg(number, quality=None)
```

`number`: один из 1…10, 45, 48, 53, 57, 59, 61, 67; None у ns_cg скрывает cutaway. `quality`: high/low/static либо None для общей настройки `persistent.ns_cg_quality`. Неизвестный ID/профиль — ValueError. ns_cg возвращает None и показывает слой над native сценой; NsAnimatedCg возвращает Displayable для native show/Transform.

High сохраняет исходные слои, формулы и 30 fps. Low — 15 fps, дыхание, глаза и первый световой эффект. Static — основа без постоянного redraw. Выбор доступен в настройках; по умолчанию High. Масштабирование native contain сохраняет пропорции полного кадра, глобальное разрешение игры не меняется. Галерея удерживает только текущий экземпляр CG в scope экрана.

```renpy
$ ns_cg(6)
$ ns_cg(6, quality="low", transition=Dissolve(1.0))
$ ns_cg(transition=Dissolve(.8))
```

Диалоговый экран и способ чтения остаются прежними. Для чистого кадра используйте native `window hide`, затем `window show`, когда текст должен вернуться. Не создавайте отдельную функцию на каждый CG.

## Имена, новый проход и заставки

| Вход | Назначение и результат |
|---|---|
| `ns_name(person)` | Каноническое имя персонажа; возвращает строку с именем после знакомства или строку-маску. Не меняет состояние. |
| `ns_reveal_name(*people)` | Добавляет канонические twob/nines/... в сохраняемую историю знакомства; возвращает None. Имя не раскрывается до сюжетного вызова. |
| `ns_reset_story()` | Новый проход: копирует утверждённые начальные значения 76 полей, очищает логические фейдеры/ручную постановку, останавливает crowd. Не сбрасывает persistent, пользовательскую громкость и межпроходную историю. None. |
| `call ns_day_intro(day_number, subtitle="")` | Native call/return: номер дня, затемнение, тишина прежних каналов, утверждённая заставка и её глитч. Не заменять отдельным Python-диспетчером. |
| `jump ns_rc4_continued` | Постоянный глитч TO BE CONTINUED и штатный возврат в меню текущей RC4. |

```renpy
$ ns_reveal_name("twob")
call ns_day_intro(1, "Слава человечеству и котлетам")
```

`nier_enter_interface()` / `nier_leave_interface()` — None, служебные парные вход/выход: вариант screen, cursor, контекст меню и привязки микшеров. Текущая точка входа уже вызывает их; внутри каждой сцены повторять не нужно. Исходные настройки основной игры восстанавливаются при выходе. Native after-load callback восстанавливает интерфейс и звук без замены формата сохранений.

## Координаты и мобильная подготовка

`ns_scale(value, viewport=None)` возвращает int для целого входного значения и float для дробного: число в системе 1920×1080 умножается на меньший коэффициент сторон. viewport — необязательная пара виртуальных размеров; по умолчанию config.screen_width/height. Побочных эффектов нет. Целые пиксели сохраняют целый тип: Ren’Py воспринимает float-позицию как долю экрана, даже если это 75.0. Для zoom передавайте дробное значение. Пример: ns_scale(75, viewport=(1280,720)) == 50. Физический экран масштабирует Ren’Py; сценарий не должен ветвиться по Android/PC. Общие данные — ns_platform.rpy. Поддержка touch использует тот же дизайн, более крупные hit targets и ползунки; настройки слотов остаются FileSave/FileLoad.

## Совместимость

Старые глобальные имена сохранены в ns_compatibility.rpy:

| Прежний вход | Актуальный вход |
|---|---|
| ns_v611_amb/music/sfx | ns_play_ambience/music/sound |
| ns_audio_volume/stop/pause/restore | ns_set_volume/ns_stop_audio/ns_pause_audio/ns_restore_audio |
| ns_v33_show(person,mood,position), ns_v33_hide | ns_show/ns_hide |
| ns_revision_stage | ns_stage |
| ns_v611_bg(key,mode,keep_cast=False) | ns_background, native transition |
| ns_cg_cutaway | ns_cg |
| ns_reset_day1, ns_v33_reset | ns_reset_story |
| ns_v611_reveal_opening | ns_reveal_opening |

ns_v611_cg(cue,mode) остаётся старым **полноэкранным сценическим** входом с ON/OFF и отложенным составом; он не идентичен cutaway ns_cg. ns_gallery_play_track/resume_menu сохранены для сериализованных старых Function actions; новая галерея использует native действия. Прежние ns_v33_* музыкальные функции и 106 меток оставлены для старых сохранений, а не рекомендованы для новых сцен. Их точные прежние контракты зафиксированы исходным коммитом и FUNCTION_AUDIT.md.

Проверки: `python tests/run_refactor.py --case routes` (и audio, audio-state, staging, cg, platform, menu, cleanup). Подробности, зависимости и ограничения — tests/README_REFACTOR.md. Не вызывать служебные `_ns_*` напрямую из сценария.

## Новые материалы дней 1–3 (06.12.2026)

Собственных функций для новых костюмов/статичных CG нет: это зарегистрированные native изображения. Пример постановки:
```renpy
$ ns_background("ext_camp_entrance_day", transition=Dissolve(.75))
show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(.28) with Dissolve(.55)
show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(.72) with Dissolve(.55)
ns_twob "Пойдём."
hide ns_d1_twob with Dissolve(.55)
hide ns_d1_popola with Dissolve(.55)
```
Смена одежды: `show ns_ed_twob automata_idle_neutral as ns_d1_twob at ns_middle(.5) with Dissolve(.55)`. Атрибуты сформированы как outfit_pose_emotion, полный каталог — ns_edition_costumes в ns_edition_assets.rpy. При ручной смене используйте тот же as-tag, чтобы не оставить две копии персонажа. Для 2–3 персонажей выбирайте разные xalign. Имена скрывает прежний механизм ns_reveal_name; новые Character не заменяют его.

Статичный полноэкранный CG поверх сцены:
```renpy
hide ns_d1_twob with Dissolve(.4)
show ns_ed_cg ed3_d3cg_15_2b_rescue as ns_ed_frame zorder 100 with Dissolve(.65)
"Текст поверх CG использует прежнюю полупрозрачную панель."
hide ns_ed_frame with Dissolve(.65)
```
Для полного просмотра без панели отдельно `window hide`, затем `window auto` перед дальнейшим диалогом. Текущий код не автоматически скрывает актёров при обычном native show CG; сценарист указывает hide, если этого требует постановка. Регистрация CG содержит fit=contain, не растягивайте по независимым осям. Список путей/названий — ns_edition_gallery; старый ns_cg(номер) сохраняет прежнюю анимацию High.

Выборы дней хранятся в native ns_edition_flags (читаемые ключи day1_*, day2_*, day3_*), маршрут второго дня — ns_edition_route 0–7. Доступ через обычные if/menu/jump. Не вызывайте ns_reset_story посреди дня; новый старт дополнительно обнуляет состояния новой редакции. Новые сцены расположены по days/SCENE_INDEX.md; старый RC6 следует сохранять отдельно для совместимости сохранений.

Три ASNAM cue: asnam_late_august_peace, asnam_the_porch_at_twilight, asnam_the_porch_duet. Для native play music рабочие OGG находятся в audio/ost; уровень .65 учитывает предварительную линейную калибровку файлов. Примеры/ограничения — AUDIO_API.md.

## Актуальный формат звука — 06.12.2026

По прямому запросу пользователя все отдельные аудиоресурсы проекта — OGG/Vorbis. Четыре ASNAM-композиции перекодированы из новых FLAC (q7, 44.1 kHz); старые MP3/WAV удалены из папки мода после внешней резервной копии. Тема меню: mm_filess/The_Unremembered_Hours.ogg, ns_edition_menu_gain=.65. Файлы четырёх песен около −20.3 LUFS, штатный множитель .65 даёт около −24 LUFS. Остальные акустические коэффициенты сохранены. Записи о прежних MP3 выше являются историей. Пробная реставрация предыдущей задачи не применялась: это перекодирование новых FLAC с линейной калибровкой.

## Галерея костюмов и оригинальный состав БЛ — 06.12.2026

Во вкладке «Спрайты» для восьми героев NieR выбирать «Костюм»: пионерская форма, оригинальный костюм Automata, прежний набор. Поза/эмоция доступны отдельно. Данные первого/второго набора берутся непосредственно из ns_edition_costumes, третий сохраняет старую анимацию ветра. В конце списка персонажей — восемь героев БЛ с оригинальными изображениями игры. ns_sprite_preview(character_index, pose_index, emotion_index, calm, close, outfit_index=0) остаётся вспомогательным screen галереи; в сценарии вызывать его не требуется.

Оригинальный персонаж в сцене: `show el normal pioneer as ns_original_el at Transform(xalign=.28, yalign=1.0) with Dissolve(.55)`, затем `hide ns_original_el with Dissolve(.55)`. Алиса использует pioneer2 в утверждённой постановке. Показы/уходы задаёт сценарист явно, не Character callback. Оригинальные файлы БЛ не копируются и не меняются.

## Обязательная плавность видимых изменений — 06.12.2026

Используйте стандартные команды и явный общий переход после группы:
```renpy
show expression "ns_ed_twob pioneer_idle_neutral" as ns_d1_twob at ns_middle(.5)
$ renpy.with_statement(Dissolve(.55), always=True)
show expression "ns_ed_twob pioneer_idle_soft_smile" as ns_d1_twob at ns_middle(.5)
$ renpy.with_statement(Dissolve(.55), always=True)
hide ns_d1_twob
$ renpy.with_statement(Dissolve(.55), always=True)
```
Сохраняйте один и тот же as-tag при смене эмоции. Пакет нескольких hide/show завершайте одним общим переходом. Между пакетом и переходом не ставьте with None/взаимодействие. renpy.with_statement — публичный native API, возвращает признак прерывания, меняет только визуальный переход; always=True не изменяет предпочтение игрока и обходит его отключённые transitions для этой операции. Быстрый пропуск остаётся штатным поведением Ren’Py. ns_background/ns_show/ns_hide/ns_stage уже используют native always=True при положительном transition. None оставлен для невидимой подготовки и пакетного последующего перехода, не для видимого переключения. Для сна сохраняйте Dissolve(2.5).

## Состояния фонов дня 3 (BG18)

Ключи и пути перечислены в `ns_day03_backgrounds.rpy`. Новая локация: `$ ns_background('int_ns_d3_bg05_cabin_ceiling_light')`. Для смены света в том же домике без исчезновения текущего персонажа:

```renpy
show ns_d1_bg v611_int_ns_d3_bg05_cabin_desk_lamp
$ renpy.with_statement(Dissolve(.75), always=True)
```

Это штатные show/with: возвращаемое значение не используется; меняется изображение фона, актёры сохраняются. Параметры, музыка и акустика помещения не переопределяются. Для перехода на другую локацию используйте ns_background с правильным int_/ext_ ключом. Не вызывайте keep_cast=True ради локального состояния новых ns_ed_ костюмов.

Техническая совместимость ns_scale (06.12.2026): прежняя сигнатура и результаты сохранены; локальное обращение к __builtin__ защищает расчёт от строкового min в общем Ren’Py store. Сценаристу не нужно сбрасывать переменные или менять вызовы ns_middle/ns_far/ns_close.


## Автобус пролога — native пример, 07.12.2026

```renpy
# sound — двигатель; ambience и nier_crowd сохраняют природу и пионеров.
play sound "mods/Nier sovyonok/audio/sfx/bus_idle_outside.ogg" loop fadeout .5 fadein 1.0
play audio "sound/sfx/ikarus_open_doors.ogg" volume .35
# В салоне стоящего автобуса подготовленная запись тише наружной.
play sound "mods/Nier sovyonok/audio/sfx/bus_idle_inside.ogg" loop fadeout .5 fadein .8
play audio "mods/Nier sovyonok/audio/sfx/bus_door_close_drrumi.ogg" volume .65
# Начало движения.
play sound "mods/Nier sovyonok/audio/sfx/bus_moving_inside.ogg" loop fadeout .7 fadein 1.2
# Затемнение при засыпании.
stop sound fadeout 2.5
```

Это последовательные примеры существующей постановки, не команда вставить весь блок в произвольное место. Дверь на штатном auto-channel audio не останавливает двигатель на sound. Уровень канала и пользовательский микшер продолжают действовать; функции природы и пионеров не заменены двигателем. Другой play sound заменит текущий двигатель.

В Ren’Py 7.4.11 при rollback audio.interact повторно ставит циклический файл в очередь без прежнего relative_volume. Поэтому уровни именно этих трёх циклов (.55 / .26 / .30 относительно оригиналов) подготовлены в файлах; сценарий использует native relative volume 1.0. Это сохраняет одинаковую амплитуду после отката без нового состояния и callbacks. На одноразовые двери эта проблема возобновления loop не распространяется. Если нужно изменить уровень всего sound, существует ns_set_volume("sound", volume=..., delay=...); это сохраняемый фейдер канала, действует до следующего изменения и требует осознанного возврата прежнего уровня. Для постоянной калибровки конкретного автобуса менять его подготовленный OGG; источники/линейные коэффициенты находятся в audit/bus_audio/sources.json. Общий API музыки/окружения этой задачей не менялся.

Метаданные источников: audio/sfx/BUS_SOURCES.md, автор/лицензия доступны в Credits.


## Зацикленные подложки — OST.LOOP.1, 07.12.2026

По прямому запросу пользователя фоновые музыкальные подложки актуального пролога и дней 1–3 играют до следующей музыкальной команды/STOP независимо от скорости чтения. В сценариях явно указаны native `play music ... loop` либо `$ ns_play_music(..., loop=True)`. Сигнатура/значение по умолчанию функции не менялись: при намеренно одноразовом исполнении используйте loop=False. Шесть сюжетных исполнений ASNAM остаются native noloop; сценические stop/fadeout, пауза на стоянке и тишина заставок сохранены. Природа, голоса пионеров и двигатель уже имеют loop. Повтор того же текущего библиотечного фона с loop=True не сбрасывает позицию; при native вызове в автобусе сохраняется прежняя проверка текущего файла.


Старые сохранения могут содержать прежний native noloop: новый loop включится при следующем запуске фоновой записи или новом входе в сцену. Автоматически восстанавливать музыку по названию сцены нельзя: это включило бы её и в намеренно тихих фрагментах. В этой версии миграция таких старых аудиоконтекстов не добавлялась.


## Контекстные вступления и паузы — 08.12.2026

OST.CONTEXT.1 уточняет прежнее правило loop: трек повторяется внутри выбранного эпизода, а смысловая смена задаёт явный fadeout/другую композицию. Не подменять паузы случайным концом файла или таймером. Останавливать только music, сохраняя утверждённое окружение. Native-пример и правила — AGENTS.md, раздел «Музыкальная драматургия»; схема API и калибровка не изменены. Актуальная тема меню — The_Unremembered_Hours.ogg / ASNAM; прежние упоминания Cold_Porcelain в примерах не являются актуальным назначением меню.


## Окружение по тексту — ENV.CONTEXT.1 (08.12.2026)

Дополнены только данные каталога и явные команды сцен. Новые ключи: `ambience_lake_shore_day` — оригинальный берег; `ambience_int_clubs_day` — локальный внутренний радиоклуб с измеренной калибровкой до примерно −43 LUFS. Существующие `ambience_boat_station_day`, `ambience_forest_day` и `ns_amb_park_birds` назначены своим локациям. API/каналы/формат сохранения не менялись.

```renpy
$ ns_play_ambience("ambience_lake_shore_day")  # уже loop=True
$ ns_play_ambience("ambience_int_clubs_day")  # локальная комната, без второго .08
play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume .55
# Вода: короткий кран отдельно от петли и природы.
play audio "sound/sfx/open_water_sink.ogg" volume .30
play sound "mods/Nier sovyonok/audio/sfx/water_sink_quiet.ogg" loop fadein .3
# ... фактическое умывание ...
stop sound fadeout .25
play audio "sound/sfx/close_water_sink.ogg" volume .28
```

Тихие цикличные файлы имеют калибровку внутри OGG и запускаются с единичным относительным volume, как ранее согласованный автобус; не возвращать поверх них множители .22/.25. У каждого начала есть явное окончание до следующей локации. Короткие эффекты — noloop. Никаких новых автоматических обработчиков реплик или диспетчеров нет. Подробные источники, авторы, лицензии и монтаж: [audit/environment_context/SOURCES.md](audit/environment_context/SOURCES.md).


## Сцены литературной редакции 3.0 (24.12.2026)

Публичные функции не изменены. Найдите главу по days/SCENE_INDEX.md; рядом с каждым окном указан номер абзаца DOCX. Пролог и дни 1–3 сохраняют edition-файлы/метки; новые дни — day_04/literary_*.rpy, day_05/literary_*.rpy. Условные сцены могут находиться внутри if соседней главы, поэтому карта важнее предположения «одна глава = один файл».

Для нового перехода с очисткой состава: `$ ns_background("ext_camp_entrance_day")`, затем обычные show нужных собеседников и общий положительный dissolve. В новых днях переходы с сохранением состава записаны явно native show того же ns_d1_bg и уведомлением ns_room_ambience; не заменять их механически scene, если спутники ещё рядом. Не оставлять tag black от прежнего затемнения над фоном.

Отсутствующая CG — `show expression Solid("#000000") as ns_ed_frame zorder 100`, затем `$ renpy.with_statement(Dissolve(.65), always=True)`. Возврат — `hide ns_ed_frame` с таким же переходом. При появлении готового рисунка заменить эту строку на native show нужного CG с тем же as-тегом. Отсутствующий полный фон использует tag ns_d1_bg; его не следует прятать через CG OFF. Список точек — MISSING_ART_LITERARY_3_0.md.

Надписи терминала/документа — Text с tag ns_lit_caption; очищаются при следующей локации/сцене с dissolve. Они не являются репликами персонажей. Обычный текст остаётся стандартным say и сохраняет действующий глитч/typewriter интерфейса.

Внутри существующего ns_edition_flags новые сценарные решения сохраняют имена разметки документа: v6_closeness, v6_council_vote, v6_d4_event, v6_signal_theory, v6_*_seam, v6_d5_ending. Это не второй playback/cast-диспетчер. Старый маршрут остаётся ns_edition_route; personal/romance для нового текста вычисляются из прежних решений: прогулка 2B, чтение 9S, ответ A2, отдых 6O, отрывок 21O, чай Белой, репетиция Деволы, команда Пополы. Самостоятельный маршрут третьего дня не добавлен. literary_joint_evening хранит только отдельно выбранный совместный вечер сестёр.

Проверки новой редакции: `python -X utf8 tests/run_refactor.py --case literary --output <новая_папка>` и `--case literary-visual`. Native-прогоны запускаются по одному. Старые сценарные анкеры строк из исторических аудитов не являются проверкой нового текста.

## LIT.BG.2 — 26.12.2026

Оригиналы БЛ брать из images/bg в archive.rpa. В ns_literary_backgrounds.rpy два ранее установленных пути переключены на штатные JPG. Для дневного сада использовать ext_apple_orchard_day, для поляны — ext_polyana_day. Карта назначений и номера абзацев находятся в audit/literary_bg_import_20261226/parts23.json.

## LIT.BG.3 — 26.12.2026

В галерее «Обычные» первые 36 фонов относятся к наборам 06 и 07. Ключи int_ns_radio_room_day, ext_ns_path_seam и int_house_of_un_predawn зарегистрированы в ns_literary_backgrounds.rpy. Ливень в ветке 9S использует mods/Nier sovyonok/audio/ambience/hard_rain.ogg с loop=True и коэффициентами .12 снаружи и .0096 внутри. Сценические CG учитываются отдельно.

## LIT.CG.1 — 26.12.2026

Если иллюстрация, предметная вставка или документ ещё не готовы, оставлять текущий фон и персонажей. Не перекрывать диалог чёрным ns_ed_frame. Пометку DOCX сохранять в комментарии. Авторские затемнения сна и переходы между днями сохранять.
