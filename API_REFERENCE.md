# Справочник API: текущая RC4.2

Статус: справочник фактически установленных сигнатур до согласования рефакторинга. Проектируемая схема находится в REFACTOR_REPORT.md. Наличие примера не означает, что известные дефекты mode, int_-акустики или состава 4+ уже исправлены.

Каталог ресурсов остаётся в существующих assets/OST модулях. Идентификаторы `b2/n9` у ns_v33_show отличаются от `twob/nines` у batch stage. Не угадывать новый идентификатор по имени персонажа.

## Сценарные входы

### ns_cg_cutaway

```python
def ns_cg_cutaway(number=None):
```

Показ/скрытие CG над сценой; сохранить тег, художественный результат и единый профиль.

`number` — Номер CG из ns_cg_layer_data; None у cutaway скрывает CG.

```renpy
$ ns_cg_cutaway(6)
$ ns_cg_cutaway()
```

[Зависимости и побочные эффекты F031](FUNCTION_AUDIT.md#f031--ns_cg_cutaway--simplify).

### ns_audio_volume

```python
def ns_audio_volume(channel, volume, delay=.4):
```

Плавный логический уровень канала; сохранять базовый коэффициент отдельно от акустики, не настройки микшера.

`channel` — Имя существующего звукового канала.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `delay` — Время изменения громкости.

```renpy
$ ns_audio_volume("ambience", .15, delay=2.0)
```

[Зависимости и побочные эффекты F039](FUNCTION_AUDIT.md#f039--ns_audio_volume--simplify).

### ns_audio_stop

```python
def ns_audio_stop(channel, fadeout=.5):
```

Остановка должна опираться на native stop без собственного active. Оставить совместимый тонкий вход; простые сценарные stop сделать native.

`channel` — Имя существующего звукового канала.; `fadeout` — Время затухания в секундах.

```renpy
$ ns_audio_stop("ambience", fadeout=1.0)
```

[Зависимости и побочные эффекты F040](FUNCTION_AUDIT.md#f040--ns_audio_stop--native).

### ns_audio_pause

```python
def ns_audio_pause(channel, paused=True):
```

Пауза принадлежит native MusicContext; оставить совместимый вход, убрать дублирующий paused из своего словаря.

`channel` — Имя существующего звукового канала.; `paused` — Приостановить или продолжить.

```renpy
$ ns_audio_pause("music", True)
$ ns_audio_pause("music", False)
```

[Зависимости и побочные эффекты F041](FUNCTION_AUDIT.md#f041--ns_audio_pause--native).

### ns_reset_day1

```python
def ns_reset_day1():
```

Сброс текущей истории; объединить таблицу исходных значений с фактическим RC4 start, сохранив значения.



```renpy
$ ns_reset_day1()  # только начало новой истории; сбрасывает её флаги
```

[Зависимости и побочные эффекты F046](FUNCTION_AUDIT.md#f046--ns_reset_day1--merge).

### ns_day_silence

```python
def ns_day_silence():
```

Остановка задействованных каналов перед заставкой; сохранить одну универсальную операцию и штатные stop.



```renpy
$ ns_day_silence()  # перед заставкой
```

[Зависимости и побочные эффекты F052](FUNCTION_AUDIT.md#f052--ns_day_silence--simplify).

### ns_day_title

```python
def ns_day_title(day):
```

Название дня с fallback; короткая общая таблица полезнее повторяющихся строк в сценарии.

`day` — Номер дня.

```renpy
$ title = ns_day_title(1)
```

[Зависимости и побочные эффекты F053](FUNCTION_AUDIT.md#f053--ns_day_title--keep).

### ns_name

```python
def ns_name(person):
```

Скрытое/известное имя по сохранённым знакомствам; самостоятельное правило истории.

`person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.

```renpy
$ display_name = ns_name("twob")
```

[Зависимости и побочные эффекты F055](FUNCTION_AUDIT.md#f055--ns_name--keep).

### ns_reveal_name

```python
def ns_reveal_name(*people):
```

Rollback-aware запись знакомства копированием списка; сохранить сюжетный контракт.

`people` — Состав персонажей; у reveal — variadic ключи знакомств.

```renpy
$ ns_reveal_name("twob", "nines")
```

[Зависимости и побочные эффекты F056](FUNCTION_AUDIT.md#f056--ns_reveal_name--keep).

### ns_revision_stage

```python
def ns_revision_stage(operations, transition=Dissolve(0.55)):
```

Пакетная постановка и необязательная авторасстановка; убрать ограничение 3, уважать manual ATL/zorder и native scene list.

`operations` — Список пакетных операций bg/show/hide/emotion.; `transition` — Объект перехода или флаг перехода старого set_cast; смотреть сигнатуру и реализацию.

```renpy
$ ns_revision_stage([("show", "twob", "v33_idle_neutral", .5)], Dissolve(.55))
```

[Зависимости и побочные эффекты F059](FUNCTION_AUDIT.md#f059--ns_revision_stage--simplify).

### ns_sprite_tag

```python
def ns_sprite_tag(who, pose, emotion, calm=False):
```

Единый формат атрибутов спрайта/calm; используется интеграцией и превью.

`who` — Ключ персонажа/отображаемое имя по контексту.; `pose` — Ключ позы из каталога.; `emotion` — Эмоция из каталога анимации.; `calm` — Безветренный вариант.

```renpy
$ image_tag = ns_sprite_tag("2b", "idle", "neutral", calm=True)
```

[Зависимости и побочные эффекты F060](FUNCTION_AUDIT.md#f060--ns_sprite_tag--keep).

### ns_v33_show

```python
def ns_v33_show(person, mood, position):
```

Текущий RC4 использует этот вход для спрайтов; имя v33 не делает его устаревшим. Сохранить совместимость, добавить ручные native параметры.

`person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.; `mood` — Эмоция/атрибут изображения.; `position` — left/right/center у ns_v33_show.

```renpy
$ ns_v33_show("b2", "idle_neutral", "center")
```

[Зависимости и побочные эффекты F067](FUNCTION_AUDIT.md#f067--ns_v33_show--simplify).

### ns_v33_hide

```python
def ns_v33_hide(person):
```

Текущий RC4 скрывает через него персонажей; совместить корректный CG-состав с native hide.

`person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.

```renpy
$ ns_v33_hide("b2")
```

[Зависимости и побочные эффекты F068](FUNCTION_AUDIT.md#f068--ns_v33_hide--simplify).

### ns_v611_bg

```python
def ns_v611_bg(key, mode, keep_cast=False):
```

Актуальная смена локации; выбирать реальный native transition, сохранять keep_cast и синхронизировать акустику источников.

`key` — Ключ ресурса/поля в соответствующем каталоге.; `mode` — Строка перехода текущего API; сейчас игнорируется — подтверждённый дефект.; `keep_cast` — Сохранить персонажей при смене фона.

```renpy
$ ns_v611_bg("ext_camp_entrance_day", "dissolve", keep_cast=False)
```

[Зависимости и побочные эффекты F072](FUNCTION_AUDIT.md#f072--ns_v611_bg--simplify).

### ns_v611_amb

```python
def ns_v611_amb(cue, volume=1.0, fadein=.9, fadeout=None, loop=True, restart=False, crowd_volume=None):
```

Составное окружение, библиотечная калибровка и акустика; универсальные параметры полезны, state mirrors не нужны.

`cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `fadein` — Время нарастания в секундах.; `fadeout` — Время затухания в секундах.; `loop` — Повторять запись.; `restart` — Принудительно начать заново.; `crowd_volume` — Независимый множитель пионеров.

```renpy
$ ns_v611_amb("ns_amb_bus", volume=.30, fadein=1.0)
```

[Зависимости и побочные эффекты F074](FUNCTION_AUDIT.md#f074--ns_v611_amb--simplify).

### ns_v611_music

```python
def ns_v611_music(cue, direction=None, volume=1.0, fadein=None, fadeout=None, loop=False, restart=False):
```

Подбор OST по сцене и однократное музыкальное намерение; отделить это от native состояния и сохранить музыкальные паузы.

`cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `direction` — Старый музыкальный аргумент вида fadein 2 или fadeout 2.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `fadein` — Время нарастания в секундах.; `fadeout` — Время затухания в секундах.; `loop` — Повторять запись.; `restart` — Принудительно начать заново.

```renpy
$ ns_v611_music("my_daily_life", volume=.50, loop=False)
```

[Зависимости и побочные эффекты F075](FUNCTION_AUDIT.md#f075--ns_v611_music--simplify).

### ns_v611_sfx

```python
def ns_v611_sfx(cue, volume=1.0, fadein=0, fadeout=0, loop=False, restart=True):
```

Обычные эффекты мигрировать на native play sound с теми же калибровкой и fades; старый параметризованный вход временно сохранить.

`cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `fadein` — Время нарастания в секундах.; `fadeout` — Время затухания в секундах.; `loop` — Повторять запись.; `restart` — Принудительно начать заново.

```renpy
$ ns_v611_sfx("sfx_knock_door7_polite", volume=.25)
```

[Зависимости и побочные эффекты F076](FUNCTION_AUDIT.md#f076--ns_v611_sfx--native).

### ns_v611_cg

```python
def ns_v611_cg(cue, mode):
```

Сейчас нет активных вызовов, но ТЗ требует исправить контракт mode. Сохранить совместимый вход и общую логику переходов, не создавать второй renderer.

`cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `mode` — Строка перехода текущего API; сейчас игнорируется — подтверждённый дефект.

```renpy
$ ns_v611_cg("cg_v6_dev_campfire_story", "dissolve")
$ ns_v611_cg("OFF", "dissolve")
```

[Зависимости и побочные эффекты F077](FUNCTION_AUDIT.md#f077--ns_v611_cg--legacy).

## Внутренние и совместимые входы

Остальные 85 определений перечислены в FUNCTION_AUDIT.md с полной сигнатурой, параметрами и примером существующего контекста. Это методы renderer, lifecycle callbacks, legacy-входы и тесты. Вызывать их в сценарии вместо входов выше без конкретной причины не следует. Правило выбора:

- Обычный показ/скрытие — native `scene/show/hide/with` там, где не нужна пакетная расстановка.
- Простые эффекты и очереди — штатные `play/stop/queue` после устранения конфликта сохраняемого API; до реализации действует текущий AUDIO_API.md.
- Акустика состава и музыкальное намерение имеют реальную политику и могут оставаться адаптерами.
- `render/visit/per_interact`, ATL clocks и Character callbacks вызывает Ren’Py. Повторно регистрировать callbacks из документации нельзя.

## После согласования

При реализации справочник обновляется вместе с кодом: стандартные объекты переходов/None, ручные Transform/ATL/zorder, качество CG и источник акустики. Несуществующие новые функции в этом справочнике не объявляются реализованными.

Подробности звука и действующие ограничения — AUDIO_API.md. Ошибки и этапы миграции — REFACTOR_REPORT.md.