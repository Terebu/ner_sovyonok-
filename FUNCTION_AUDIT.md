> Исторический аудит baseline b9a8758 до реализации. Категории ниже — исходные предложения, не текущие сигнатуры. Результаты реализации: REFACTOR_REPORT.md; актуальный API: API_REFERENCE.md; измерения: audit/refactor_rc4/results.

# Каталог функций RC4 перед рефакторингом

Дата: 30 ноября 2026 года. Все 103 определения из 72 активных RPY; 77 рабочих и 26 тестовых. Категории — предложение для согласования, не запись об уже выполненном удалении.

Названия версий не определяют категорию. Методы `visit/render/per_interact` вызываются движком даже при нуле текстовых ссылок. Статические ссылки включают косвенные callbacks; это консервативный граф, а не доказательство отсутствия вызова из сохранения или генератора.

| Категория | Определений |
| --- | --- |
| KEEP | 31 |
| SIMPLIFY | 48 |
| NATIVE | 7 |
| MERGE | 6 |
| LEGACY | 8 |
| REMOVE | 3 |

Каждая сигнатура ниже содержит текущие значения по умолчанию. Примеры взяты из актуального вызывающего кода либо показывают публичный вход. Для внутренних callback аргументы предоставляет движок; примеры регистрации не надо повторно выполнять в проекте.

## F001 — ns_continued_glitch_clock — KEEP

Источник: `days/continued.rpy:3`.

```python
def ns_continued_glitch_clock(trans, st, at):
```

**Назначение и необходимость:** Постоянный глитч завершающей заставки; ATL callback нужен для согласованного эффекта.

**Параметры:** `trans` — ATL Transform, который callback изменяет.; `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.get_renderer_info.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `days/continued.rpy:13`

**Native-вариант/действие:** KEEP. Постоянный глитч завершающей заставки; ATL callback нужен для согласованного эффекта.

Пример использования в существующем контексте:

```renpy
function ns_continued_glitch_clock
```

## F002 — ns_room_ambience — SIMPLIFY

Источник: `nier_audio.rpy:46`.

```python
def ns_room_ambience(location):
```

**Назначение и необходимость:** Применение акустики при смене локации; учитывать метаданные источника вместо безусловного int_.

**Параметры:** `location` — Ключ/имя текущего фона.

**Зависимости:** `_ns_audio_apply_volume`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_v33_runtime.rpy:54`; `ns_v611_runtime.rpy:15`

**Native-вариант/действие:** SIMPLIFY. Применение акустики при смене локации; учитывать метаданные источника вместо безусловного int_.

Пример использования в существующем контексте:

```renpy
ns_room_ambience(bg)
```

## F003 — nier_sync_audio — SIMPLIFY

Источник: `nier_audio.rpy:50`.

```python
def nier_sync_audio(active):
```

**Назначение и необходимость:** Привязка приватных микшеров и возврат прежних уровней; сохранить lifecycle, сократить повторную работу.

**Параметры:** `active` — Флаг активности интерфейса мода.

**Зависимости:** `NierAudioScope`, `_preferences`, `ns_audio_control_channels`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.audio.audio.get_channel, renpy.music.set_mixer, renpy.music.set_volume, renpy.music.stop, renpy.save_persistent.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `nier_interface.rpy:18`

**Native-вариант/действие:** SIMPLIFY. Привязка приватных микшеров и возврат прежних уровней; сохранить lifecycle, сократить повторную работу.

Пример использования в существующем контексте:

```renpy
nier_sync_audio(active)
```

## F004 — ns_restore_audio_after_load — MERGE

Источник: `nier_audio.rpy:82`.

```python
def ns_restore_audio_after_load():
```

**Назначение и необходимость:** Проверка активности и вызов восстановления; объединить с уже существующим after-load входом без нового callback.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `ns_audio_restore`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `nier_interface.rpy:54`

**Native-вариант/действие:** MERGE. Проверка активности и вызов восстановления; объединить с уже существующим after-load входом без нового callback.

Пример использования в существующем контексте:

```renpy
ns_restore_audio_after_load()
```

## F005 — nier_sync_interface — SIMPLIFY

Источник: `nier_interface.rpy:14`.

```python
def nier_sync_interface():
```

**Назначение и необходимость:** Выбор вариантов экранов, курсора и микшеров; обновлять только фактически изменившееся состояние.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `config`, `nier_sync_audio`, `store`

**Побочные эффекты:** store writes: default_mouse, ns_studio_intro_seen; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `nier_interface.rpy:33`; `nier_interface.rpy:38`; `nier_interface.rpy:53`; `nier_interface.rpy:57`

**Native-вариант/действие:** SIMPLIFY. Выбор вариантов экранов, курсора и микшеров; обновлять только фактически изменившееся состояние.

Пример использования в существующем контексте:

```renpy
nier_sync_interface()
```

## F006 — nier_enter_interface — KEEP

Источник: `nier_interface.rpy:27`.

```python
def nier_enter_interface():
```

**Назначение и необходимость:** Вход в интерфейс мода с сохранением прежнего game menu и мыши; реальная граница интеграции.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `nier_sync_interface`, `store`

**Побочные эффекты:** store writes: _game_menu_screen, nier_previous_game_menu, nier_previous_mouse, nier_ui_active; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `days/start.rpy:3`; `nier_menu.rpy:163`; `ns_day1.rpy:5`; `ns_prologue.rpy:111`; `ns_v33_story.rpy:34`; всего 10 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** KEEP. Вход в интерфейс мода с сохранением прежнего game menu и мыши; реальная граница интеграции.

Пример использования в существующем контексте:

```renpy
$ nier_enter_interface()
```

## F007 — nier_leave_interface — KEEP

Источник: `nier_interface.rpy:35`.

```python
def nier_leave_interface():
```

**Назначение и необходимость:** Возврат интерфейса и звука оригинальной игры; отдельная явная граница выхода полезна.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `nier_sync_interface`, `store`

**Побочные эффекты:** store writes: _game_menu_screen, nier_ui_active; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `nier_menu.rpy:177`

**Native-вариант/действие:** KEEP. Возврат интерфейса и звука оригинальной игры; отдельная явная граница выхода полезна.

Пример использования в существующем контексте:

```renpy
$ nier_leave_interface()
```

## F008 — nier_prepare_say — KEEP

Источник: `nier_interface.rpy:40`.

```python
def nier_prepare_say():
```

**Назначение и необходимость:** Копия widget_properties перед стилями диалога: защищает оригинальные Character от мутации.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.display.screen.current_screen.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `nier_interface.rpy:134`

**Native-вариант/действие:** KEEP. Копия widget_properties перед стилями диалога: защищает оригинальные Character от мутации.

Пример использования в существующем контексте:

```renpy
$ nier_prepare_say()
```

## F009 — nier_after_load_interface — SIMPLIFY

Источник: `nier_interface.rpy:47`.

```python
def nier_after_load_interface():
```

**Назначение и необходимость:** Существующий callback загрузки: восстановление маршрутизации и интерфейса; сохранить единственную точку входа.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `NierAudioScope`, `nier_sync_interface`, `ns_restore_audio_after_load`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `nier_interface.rpy:58`

**Native-вариант/действие:** SIMPLIFY. Существующий callback загрузки: восстановление маршрутизации и интерфейса; сохранить единственную точку входа.

Пример использования в существующем контексте:

```renpy
config.after_load_callbacks.append(nier_after_load_interface)
```

## F010 — nier_signal_clock — KEEP

Источник: `nier_signal.rpy:52`.

```python
def nier_signal_clock(trans, st, at):
```

**Назначение и необходимость:** Передача времени шейдеру главного меню; стандартный ATL function callback.

**Параметры:** `trans` — ATL Transform, который callback изменяет.; `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `nier_signal.rpy:59`

**Native-вариант/действие:** KEEP. Передача времени шейдеру главного меню; стандартный ATL function callback.

Пример использования в существующем контексте:

```renpy
function nier_signal_clock
```

## F011 — NsSpriteIdle.__init__ — KEEP

Источник: `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:9`.

```python
def __init__(self, size, bottom, origin, frames, calm, seed, **properties):
```

**Назначение и необходимость:** Создание анимированного спрайта по подготовленным кадрам без замены художественного результата.

**Параметры:** `size` — Размер исходного холста (ширина, высота).; `bottom` — Положение подошв в исходном холсте.; `origin` — Смещение обрезанного материала в исходном холсте.; `frames` — Матрица подготовленных кадров.; `calm` — Безветренный вариант.; `seed` — Стабильная фаза анимации.; `properties` — Стандартные свойства Ren’Py Displayable.

**Зависимости:** `NsSpriteIdle`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:8`; `nier_sprite_demo/game/ns_sprite_anim/images.rpy:19`; `nier_sprite_demo/game/ns_sprite_anim/images.rpy:20`

**Native-вариант/действие:** KEEP. Создание анимированного спрайта по подготовленным кадрам без замены художественного результата.

Пример использования в существующем контексте:

```renpy
class NsSpriteIdle(renpy.Displayable):
```

## F012 — NsSpriteIdle.visit — KEEP

Источник: `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:18`.

```python
def visit(self):
```

**Назначение и необходимость:** Протокол предсказания Displayable; отсутствие текстовых вызовов не означает неиспользуемость.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** Нет явных текстовых ссылок.; RenPy Displayable protocol

**Native-вариант/действие:** KEEP. Протокол предсказания Displayable; отсутствие текстовых вызовов не означает неиспользуемость.

Пример использования в существующем контексте:

```renpy
# Метод вызывает Ren’Py у зарегистрированного NsSpriteIdle при обходе displayable.
```

## F013 — NsSpriteIdle.per_interact — KEEP

Источник: `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:21`.

```python
def per_interact(self):
```

**Назначение и необходимость:** Обновление спрайта при переключении уменьшения эффектов; engine callback.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.redraw.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** Нет явных текстовых ссылок.; RenPy Displayable protocol

**Native-вариант/действие:** KEEP. Обновление спрайта при переключении уменьшения эффектов; engine callback.

Пример использования в существующем контексте:

```renpy
# Метод вызывает Ren’Py при новом взаимодействии; пример входа: show ns_2b idle neutral.
```

## F014 — NsSpriteIdle.blink_frame — KEEP

Источник: `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:25`.

```python
def blink_frame(self, clock):
```

**Назначение и необходимость:** Детерминированный выбор кадра моргания; часть renderer, не сценарный диспетчер.

**Параметры:** `clock` — Текущее время анимации.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:45`

**Native-вариант/действие:** KEEP. Детерминированный выбор кадра моргания; часть renderer, не сценарный диспетчер.

Пример использования в существующем контексте:

```renpy
face_frame = 0 if reduce_fx else self.blink_frame(at)
```

## F015 — NsSpriteIdle.wind_frame — KEEP

Источник: `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:35`.

```python
def wind_frame(self, clock):
```

**Назначение и необходимость:** Детерминированный выбор ветра/calm по времени и seed; сохранить текущую анимацию.

**Параметры:** `clock` — Текущее время анимации.

**Зависимости:** `ns_sprite_math`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:46`

**Native-вариант/действие:** KEEP. Детерминированный выбор ветра/calm по времени и seed; сохранить текущую анимацию.

Пример использования в существующем контексте:

```renpy
wind_frame = 3 if reduce_fx else self.wind_frame(at)
```

## F016 — NsSpriteIdle.render — KEEP

Источник: `nier_sprite_demo/game/ns_sprite_anim/animation.rpy:42`.

```python
def render(self, width, height, st, at):
```

**Назначение и необходимость:** Рендер кадра, дыхания и ветра; native show не заменяет внутреннюю композицию предоставленных материалов.

**Параметры:** `width` — Доступная ширина рендера.; `height` — Доступная высота рендера.; `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.

**Зависимости:** `NsSpriteIdle.blink_frame`, `NsSpriteIdle.wind_frame`, `ns_sprite_math`, `persistent`, `tile`, `wind_frame`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.Render, renpy.redraw, renpy.render.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** Нет явных текстовых ссылок.; RenPy Displayable protocol

**Native-вариант/действие:** KEEP. Рендер кадра, дыхания и ветра; native show не заменяет внутреннюю композицию предоставленных материалов.

Пример использования в существующем контексте:

```renpy
show ns_2b idle neutral  # render вызывает движок, не автор сценария
```

## F017 — ns_sprite_register — KEEP

Источник: `nier_sprite_demo/game/ns_sprite_anim/images.rpy:7`.

```python
def ns_sprite_register(who, pose, size, bottom, origin, area, body, face, wind, emotions, seed):
```

**Назначение и необходимость:** Регистрация поз и эмоций из данных; универсальный init helper вместо функции на каждого персонажа.

**Параметры:** `who` — Ключ персонажа/отображаемое имя по контексту.; `pose` — Ключ позы из каталога.; `size` — Размер исходного холста (ширина, высота).; `bottom` — Положение подошв в исходном холсте.; `origin` — Смещение обрезанного материала в исходном холсте.; `area` — Размер объединяемого обрезанного изображения.; `body` — Координаты слоя тела.; `face` — Координаты слоя лица.; `wind` — Координаты слоя ветра.; `emotions` — Каталог эмоций и наличия кадров моргания.; `seed` — Стабильная фаза анимации.

**Зависимости:** `NsSpriteIdle`, `ns_sprite_asset_root`, `ns_sprite_catalog`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.image.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `nier_sprite_demo/game/ns_sprite_anim/images.rpy:22`; `nier_sprite_demo/game/ns_sprite_anim/images.rpy:25`; `nier_sprite_demo/game/ns_sprite_anim/images.rpy:28`; `nier_sprite_demo/game/ns_sprite_anim/images.rpy:31`; `nier_sprite_demo/game/ns_sprite_anim/images.rpy:34`; всего 29 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** KEEP. Регистрация поз и эмоций из данных; универсальный init helper вместо функции на каждого персонажа.

Пример использования в существующем контексте:

```renpy
ns_sprite_register('6o', 'excited', (945, 1680), 1654, (244, 29), (436, 1625),
```

## F018 — nier_reset_speech_reveal — KEEP

Источник: `nier_text_reveal.rpy:16`.

```python
def nier_reset_speech_reveal():
```

**Назначение и необходимость:** Сброс runtime-серии глитча реплики; нужна реакция на загрузку и новую строку.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `NierRevealTiming`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Счётчики NierRevealTiming runtime-only, намеренно не являются сюжетным состоянием; after-load сбрасывает эффект. Native набором/skip владеет Ren’Py.

**Вызывающие компоненты:** `nier_text_reveal.rpy:26`; `nier_text_reveal.rpy:32`

**Native-вариант/действие:** KEEP. Сброс runtime-серии глитча реплики; нужна реакция на загрузку и новую строку.

Пример использования в существующем контексте:

```renpy
nier_reset_speech_reveal()
```

## F019 — nier_reset_credit_reveal — KEEP

Источник: `nier_text_reveal.rpy:19`.

```python
def nier_reset_credit_reveal():
```

**Назначение и необходимость:** Сброс runtime-серии появления титров; отдельный независимый канал времени эффекта.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `NierRevealTiming`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Счётчики NierRevealTiming runtime-only, намеренно не являются сюжетным состоянием; after-load сбрасывает эффект. Native набором/skip владеет Ren’Py.

**Вызывающие компоненты:** `nier_text_reveal.rpy:33`; `ns_prologue.rpy:48`; `ns_prologue.rpy:84`

**Native-вариант/действие:** KEEP. Сброс runtime-серии появления титров; отдельный независимый канал времени эффекта.

Пример использования в существующем контексте:

```renpy
config.after_load_callbacks.append(nier_reset_credit_reveal)
```

## F020 — nier_speech_reveal_event — KEEP

Источник: `nier_text_reveal.rpy:22`.

```python
def nier_speech_reveal_event(event, **kwargs):
```

**Назначение и необходимость:** Связь Character callbacks с набором текста и глитчем; штатный протокол событий.

**Параметры:** `event` — Событие Character callback.; `kwargs` — Именованные аргументы движка или вызывающего компонента.

**Зависимости:** `NierRevealTiming`, `nier_reset_speech_reveal`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Счётчики NierRevealTiming runtime-only, намеренно не являются сюжетным состоянием; after-load сбрасывает эффект. Native набором/skip владеет Ren’Py.

**Вызывающие компоненты:** `nier_text_reveal.rpy:31`

**Native-вариант/действие:** KEEP. Связь Character callbacks с набором текста и глитчем; штатный протокол событий.

Пример использования в существующем контексте:

```renpy
config.all_character_callbacks.append(nier_speech_reveal_event)
```

## F021 — nier_update_reveal — KEEP

Источник: `nier_text_reveal.rpy:35`.

```python
def nier_update_reveal(trans, started, typing=False):
```

**Назначение и необходимость:** Общая формула эффекта появления, с fallback для renderer без shaders; уже устраняет дублирование.

**Параметры:** `trans` — ATL Transform, который callback изменяет.; `started` — Runtime-отметка начала эффекта.; `typing` — Признак продолжающегося набора текста.

**Зависимости:** `nier_reveal_time`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.get_renderer_info.

**Сохранения/rollback:** Счётчики NierRevealTiming runtime-only, намеренно не являются сюжетным состоянием; after-load сбрасывает эффект. Native набором/skip владеет Ren’Py.

**Вызывающие компоненты:** `nier_text_reveal.rpy:54`; `nier_text_reveal.rpy:63`

**Native-вариант/действие:** KEEP. Общая формула эффекта появления, с fallback для renderer без shaders; уже устраняет дублирование.

Пример использования в существующем контексте:

```renpy
return nier_update_reveal(trans, NierRevealTiming.speech_started, typed and NierRevealTiming.speech_typing)
```

## F022 — nier_speech_reveal_clock — KEEP

Источник: `nier_text_reveal.rpy:50`.

```python
def nier_speech_reveal_clock(trans, st, at, typed=False):
```

**Назначение и необходимость:** Отслеживание начала реплики по runtime-серии и вызов общей формулы эффекта.

**Параметры:** `trans` — ATL Transform, который callback изменяет.; `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.; `typed` — Включение варианта эффекта для набора текста.

**Зависимости:** `NierRevealTiming`, `nier_reveal_time`, `nier_update_reveal`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Счётчики NierRevealTiming runtime-only, намеренно не являются сюжетным состоянием; after-load сбрасывает эффект. Native набором/skip владеет Ren’Py.

**Вызывающие компоненты:** `nier_text_reveal.rpy:57`; `nier_text_reveal.rpy:111`

**Native-вариант/действие:** KEEP. Отслеживание начала реплики по runtime-серии и вызов общей формулы эффекта.

Пример использования в существующем контексте:

```renpy
return nier_speech_reveal_clock(trans, st, at, typed=True)
```

## F023 — nier_typed_reveal_clock — KEEP

Источник: `nier_text_reveal.rpy:56`.

```python
def nier_typed_reveal_clock(trans, st, at):
```

**Назначение и необходимость:** Адаптация сигнатуры ATL function к варианту typing; замена partial не упростит контракт.

**Параметры:** `trans` — ATL Transform, который callback изменяет.; `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.

**Зависимости:** `nier_speech_reveal_clock`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Счётчики NierRevealTiming runtime-only, намеренно не являются сюжетным состоянием; after-load сбрасывает эффект. Native набором/skip владеет Ren’Py.

**Вызывающие компоненты:** `nier_text_reveal.rpy:121`

**Native-вариант/действие:** KEEP. Адаптация сигнатуры ATL function к варианту typing; замена partial не упростит контракт.

Пример использования в существующем контексте:

```renpy
function nier_typed_reveal_clock
```

## F024 — nier_credit_reveal_clock — KEEP

Источник: `nier_text_reveal.rpy:59`.

```python
def nier_credit_reveal_clock(trans, st, at):
```

**Назначение и необходимость:** Независимое время титров при общей формуле появления.

**Параметры:** `trans` — ATL Transform, который callback изменяет.; `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.

**Зависимости:** `NierRevealTiming`, `nier_reveal_time`, `nier_update_reveal`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Счётчики NierRevealTiming runtime-only, намеренно не являются сюжетным состоянием; after-load сбрасывает эффект. Native набором/skip владеет Ren’Py.

**Вызывающие компоненты:** `nier_text_reveal.rpy:116`

**Native-вариант/действие:** KEEP. Независимое время титров при общей формуле появления.

Пример использования в существующем контексте:

```renpy
function nier_credit_reveal_clock
```

## F025 — NsAnimatedCg.__init__ — SIMPLIFY

Источник: `ns_animated_cg.rpy:265`.

```python
def __init__(self, number):
```

**Назначение и необходимость:** Создание слоёв одного CG; добавить профиль качества и ограничить подготовку реально нужных слоёв.

**Параметры:** `number` — Номер CG из ns_cg_layer_data; None у cutaway скрывает CG.

**Зависимости:** `NsAnimatedCg`, `NsAnimatedCg.asset`, `NsAnimatedCg.tile`, `ns_cg_layer_data`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** `ns_animated_cg.rpy:264`; `ns_animated_cg.rpy:325`; `ns_animated_cg.rpy:328`; `ns_animated_cg.rpy:351`; `tests/ns_launch_smoke.rpy:117`

**Native-вариант/действие:** SIMPLIFY. Создание слоёв одного CG; добавить профиль качества и ограничить подготовку реально нужных слоёв.

Пример использования в существующем контексте:

```renpy
add NsAnimatedCg(6)  # внутри screen
```

## F026 — NsAnimatedCg.asset — SIMPLIFY

Источник: `ns_animated_cg.rpy:274`.

```python
def asset(self, filename):
```

**Назначение и необходимость:** Кэш Image внутри одного CG; сохранить ограниченный lifecycle вместо глобального кэша всех CG.

**Параметры:** `filename` — Имя файла в текущем каталоге/канале.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** `ns_animated_cg.rpy:269`; `ns_animated_cg.rpy:281`

**Native-вариант/действие:** SIMPLIFY. Кэш Image внутри одного CG; сохранить ограниченный lifecycle вместо глобального кэша всех CG.

Пример использования в существующем контексте:

```renpy
self.base = self.asset(base)
```

## F027 — NsAnimatedCg.tile — KEEP

Источник: `ns_animated_cg.rpy:279`.

```python
def tile(self, frame):
```

**Назначение и необходимость:** Преобразование записи экспортированных слоёв в изображение и позицию; чистый форматный helper.

**Параметры:** `frame` — Запись слоя: файл, x, y, ширина, высота.

**Зависимости:** `NsAnimatedCg.asset`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** `ns_animated_cg.rpy:270`; `ns_animated_cg.rpy:271`; `ns_animated_cg.rpy:272`

**Native-вариант/действие:** KEEP. Преобразование записи экспортированных слоёв в изображение и позицию; чистый форматный helper.

Пример использования в существующем контексте:

```renpy
self.breath = [[self.tile(frame) for frame in frames] for frames in breath]
```

## F028 — NsAnimatedCg.visit — SIMPLIFY

Источник: `ns_animated_cg.rpy:283`.

```python
def visit(self):
```

**Назначение и необходимость:** Список предсказываемых ресурсов; ограничивать профилем качества и проверять память, не удалять engine method.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** Нет явных текстовых ссылок.; RenPy Displayable protocol

**Native-вариант/действие:** SIMPLIFY. Список предсказываемых ресурсов; ограничивать профилем качества и проверять память, не удалять engine method.

Пример использования в существующем контексте:

```renpy
add NsAnimatedCg(6)  # движок вызывает visit для предсказания ресурсов
```

## F029 — NsAnimatedCg.render — SIMPLIFY

Источник: `ns_animated_cg.rpy:286`.

```python
def render(self, width, height, st, at):
```

**Назначение и необходимость:** Композиция дыхания, моргания и света; добавить High/Low/Static и единую границу масштабирования.

**Параметры:** `width` — Доступная ширина рендера.; `height` — Доступная высота рендера.; `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.

**Зависимости:** `draw`, `ns_cg_math`, `tile`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.Render, renpy.redraw, renpy.render.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** Нет явных текстовых ссылок.; RenPy Displayable protocol

**Native-вариант/действие:** SIMPLIFY. Композиция дыхания, моргания и света; добавить High/Low/Static и единую границу масштабирования.

Пример использования в существующем контексте:

```renpy
add NsAnimatedCg(6)  # внутри screen; render вызывает движок
```

## F030 — NsAnimatedCg.render.draw — KEEP

Источник: `ns_animated_cg.rpy:290`.

```python
def draw(tile, opacity=1.0, dx=0.0, dy=0.0):
```

**Назначение и необходимость:** Локальная операция отрисовки слоя с alpha и смещением; не выносить в отдельную глобальную абстракцию.

**Параметры:** `tile` — Разрешённый слой с его координатами.; `opacity` — Прозрачность слоя.; `dx` — Дополнительное смещение по X.; `dy` — Дополнительное смещение по Y.

**Зависимости:** `tile`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.render.

**Сохранения/rollback:** Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.

**Вызывающие компоненты:** Нет явных текстовых ссылок.

**Native-вариант/действие:** KEEP. Локальная операция отрисовки слоя с alpha и смещением; не выносить в отдельную глобальную абстракцию.

Пример использования в существующем контексте:

```renpy
# Вызывается протоколом/вложенным кодом; самостоятельного сценарного входа нет.
```

## F031 — ns_cg_cutaway — SIMPLIFY

Источник: `ns_animated_cg.rpy:321`.

```python
def ns_cg_cutaway(number=None):
```

**Назначение и необходимость:** Показ/скрытие CG над сценой; сохранить тег, художественный результат и единый профиль.

**Параметры:** `number` — Номер CG из ns_cg_layer_data; None у cutaway скрывает CG.

**Зависимости:** `NsAnimatedCg`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.hide, renpy.show, renpy.with_statement.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `days/day_01/002_v3p02.rpy:11`; `days/day_01/002_v3p02.rpy:26`; `days/day_01/007_v3p06.rpy:19`; `days/day_01/007_v3p06.rpy:24`; `days/day_01/015_v3d1b2.rpy:9`; всего 14 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Показ/скрытие CG над сценой; сохранить тег, художественный результат и единый профиль.

Пример использования в существующем контексте:

```renpy
$ ns_cg_cutaway(6)
$ ns_cg_cutaway()
```

## F032 — ns_cg_gallery_image — MERGE

Источник: `ns_animated_cg.rpy:350`.

```python
def ns_cg_gallery_image(number, scale):
```

**Назначение и необходимость:** Галерейная фабрика того же renderer; использовать общий путь получения видимого CG без постоянных новых экземпляров.

**Параметры:** `number` — Номер CG из ns_cg_layer_data; None у cutaway скрывает CG.; `scale` — Масштаб превью.

**Зависимости:** `NsAnimatedCg`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_background_gallery.rpy:80`; `ns_background_gallery.rpy:219`

**Native-вариант/действие:** MERGE. Галерейная фабрика того же renderer; использовать общий путь получения видимого CG без постоянных новых экземпляров.

Пример использования в существующем контексте:

```renpy
add (ns_cg_gallery_image(current[1], 1.0) if category == "scenes" else current[1]):
```

## F033 — _ns_audio_number — KEEP

Источник: `ns_audio_api.rpy:10`.

```python
def _ns_audio_number(value, name, limit=None):
```

**Назначение и необходимость:** Проверка диапазона и конечности чисел; нужна для понятных ошибок публичного volume API.

**Параметры:** `value` — Проверяемое число или ожидаемое значение по контексту.; `name` — Имя поля/экранной сущности для диагностики.; `limit` — Необязательная верхняя граница.

**Зависимости:** `ns_audio_math`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_audio_api.rpy:24`; `ns_audio_api.rpy:25`; `ns_audio_api.rpy:26`; `ns_audio_api.rpy:34`; `ns_audio_api.rpy:71`; всего 9 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** KEEP. Проверка диапазона и конечности чисел; нужна для понятных ошибок публичного volume API.

Пример использования в существующем контексте:

```renpy
return (_ns_audio_number(volume, "volume", 1.0),
```

## F034 — _ns_audio_options — SIMPLIFY

Источник: `ns_audio_api.rpy:21`.

```python
def _ns_audio_options(volume, fadein, fadeout, loop, restart):
```

**Назначение и необходимость:** Общая валидация громкости/затуханий/флагов; оставить компактной, не дублировать по входам.

**Параметры:** `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `fadein` — Время нарастания в секундах.; `fadeout` — Время затухания в секундах.; `loop` — Повторять запись.; `restart` — Принудительно начать заново.

**Зависимости:** `_ns_audio_number`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_audio_api.rpy:52`; `ns_v611_runtime.rpy:31`; `ns_v611_runtime.rpy:68`; `ns_v611_runtime.rpy:90`

**Native-вариант/действие:** SIMPLIFY. Общая валидация громкости/затуханий/флагов; оставить компактной, не дублировать по входам.

Пример использования в существующем контексте:

```renpy
volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
```

## F035 — _ns_audio_resolve — SIMPLIFY

Источник: `ns_audio_api.rpy:28`.

```python
def _ns_audio_resolve(cue, files, gains):
```

**Назначение и необходимость:** Разрешение ключа/прямого пути и калибровки; единый каталог и loader Ren’Py, без второго поиска ресурсов.

**Параметры:** `cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `files` — Таблица ключ → файл.; `gains` — Таблица калибровочных коэффициентов.

**Зависимости:** `_ns_audio_number`, `ns_audio_string`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.loadable.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_v611_runtime.rpy:39`; `ns_v611_runtime.rpy:74`; `ns_v611_runtime.rpy:78`; `ns_v611_runtime.rpy:94`

**Native-вариант/действие:** SIMPLIFY. Разрешение ключа/прямого пути и калибровки; единый каталог и loader Ren’Py, без второго поиска ресурсов.

Пример использования в существующем контексте:

```renpy
path, gain = _ns_audio_resolve(nature_cue, ns_v611_ambience_files, ns_v611_amb_gains)
```

## F036 — _ns_audio_state — MERGE

Источник: `ns_audio_api.rpy:36`.

```python
def _ns_audio_state(channel, state):
```

**Назначение и необходимость:** Копирование зеркального аудиословаря; после миграции объединить с минимальным состоянием логических уровней.

**Параметры:** `channel` — Имя существующего звукового канала.; `state` — Копируемое состояние канала.

**Зависимости:** `store`

**Побочные эффекты:** store writes: ns_audio_channels; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_audio_api.rpy:58`; `ns_audio_api.rpy:75`; `ns_audio_api.rpy:85`; `ns_audio_api.rpy:97`

**Native-вариант/действие:** MERGE. Копирование зеркального аудиословаря; после миграции объединить с минимальным состоянием логических уровней.

Пример использования в существующем контексте:

```renpy
_ns_audio_state(channel, state)
```

## F037 — _ns_audio_apply_volume — SIMPLIFY

Источник: `ns_audio_api.rpy:41`.

```python
def _ns_audio_apply_volume(channel, delay=0, location=None):
```

**Назначение и необходимость:** Сведение сценического и комнатного множителей; room_sensitive относится к источнику, не ко всему int_.

**Параметры:** `channel` — Имя существующего звукового канала.; `delay` — Время изменения громкости.; `location` — Ключ/имя текущего фона.

**Зависимости:** `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.audio.audio.get_channel, renpy.music.set_volume.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `nier_audio.rpy:48`; `ns_audio_api.rpy:59`; `ns_audio_api.rpy:76`; `ns_audio_api.rpy:102`

**Native-вариант/действие:** SIMPLIFY. Сведение сценического и комнатного множителей; room_sensitive относится к источнику, не ко всему int_.

Пример использования в существующем контексте:

```renpy
_ns_audio_apply_volume(channel, delay=.65, location=location)
```

## F038 — _ns_audio_play — SIMPLIFY

Источник: `ns_audio_api.rpy:51`.

```python
def _ns_audio_play(cue, path, channel, gain, volume, fadein, fadeout, loop, restart=False):
```

**Назначение и необходимость:** Общий вызов renpy.music.play; убрать зеркала native-состояния и сохранить только нужную политику/параметры.

**Параметры:** `cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `path` — Разрешённый путь к звуковому файлу.; `channel` — Имя существующего звукового канала.; `gain` — Калибровочный коэффициент записи.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `fadein` — Время нарастания в секундах.; `fadeout` — Время затухания в секундах.; `loop` — Повторять запись.; `restart` — Принудительно начать заново.

**Зависимости:** `_ns_audio_apply_volume`, `_ns_audio_options`, `_ns_audio_state`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.music.get_playing, renpy.music.play, renpy.music.set_pause.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_audio_api.rpy:108`; `ns_v611_runtime.rpy:43`; `ns_v611_runtime.rpy:49`; `ns_v611_runtime.rpy:86`; `ns_v611_runtime.rpy:95`

**Native-вариант/действие:** SIMPLIFY. Общий вызов renpy.music.play; убрать зеркала native-состояния и сохранить только нужную политику/параметры.

Пример использования в существующем контексте:

```renpy
_ns_audio_play(state["cue"], state["path"], channel, state["gain"],
```

## F039 — ns_audio_volume — SIMPLIFY

Источник: `ns_audio_api.rpy:68`.

```python
def ns_audio_volume(channel, volume, delay=.4):
```

**Назначение и необходимость:** Плавный логический уровень канала; сохранять базовый коэффициент отдельно от акустики, не настройки микшера.

**Параметры:** `channel` — Имя существующего звукового канала.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `delay` — Время изменения громкости.

**Зависимости:** `_ns_audio_apply_volume`, `_ns_audio_number`, `_ns_audio_state`, `ns_audio_control_channels`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `nier_menu.rpy:170`; `ns_v611_runtime.rpy:48`; `ns_v611_runtime.rpy:84`

**Native-вариант/действие:** SIMPLIFY. Плавный логический уровень канала; сохранять базовый коэффициент отдельно от акустики, не настройки микшера.

Пример использования в существующем контексте:

```renpy
$ ns_audio_volume("ambience", .15, delay=2.0)
```

## F040 — ns_audio_stop — NATIVE

Источник: `ns_audio_api.rpy:78`.

```python
def ns_audio_stop(channel, fadeout=.5):
```

**Назначение и необходимость:** Остановка должна опираться на native stop без собственного active. Оставить совместимый тонкий вход; простые сценарные stop сделать native.

**Параметры:** `channel` — Имя существующего звукового канала.; `fadeout` — Время затухания в секундах.

**Зависимости:** `_ns_audio_number`, `_ns_audio_state`, `ns_audio_control_channels`, `store`

**Побочные эффекты:** store writes: ns_active_ambience_cue, ns_v611_last_underscore; setattr: False; engine calls: renpy.music.channel_defined, renpy.music.stop.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_day_intro.rpy:11`; `ns_v611_runtime.rpy:35`; `ns_v611_runtime.rpy:36`; `ns_v611_runtime.rpy:46`; `ns_v611_runtime.rpy:70`; всего 6 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** NATIVE. Остановка должна опираться на native stop без собственного active. Оставить совместимый тонкий вход; простые сценарные stop сделать native.

Пример использования в существующем контексте:

```renpy
$ ns_audio_stop("ambience", fadeout=1.0)
```

## F041 — ns_audio_pause — NATIVE

Источник: `ns_audio_api.rpy:92`.

```python
def ns_audio_pause(channel, paused=True):
```

**Назначение и необходимость:** Пауза принадлежит native MusicContext; оставить совместимый вход, убрать дублирующий paused из своего словаря.

**Параметры:** `channel` — Имя существующего звукового канала.; `paused` — Приостановить или продолжить.

**Зависимости:** `_ns_audio_state`, `ns_audio_control_channels`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.music.set_pause.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_audio_api.rpy:111`

**Native-вариант/действие:** NATIVE. Пауза принадлежит native MusicContext; оставить совместимый вход, убрать дублирующий paused из своего словаря.

Пример использования в существующем контексте:

```renpy
$ ns_audio_pause("music", True)
$ ns_audio_pause("music", False)
```

## F042 — ns_audio_restore — SIMPLIFY

Источник: `ns_audio_api.rpy:100`.

```python
def ns_audio_restore():
```

**Назначение и необходимость:** Восстановление уровня/миграция сохранения; native контекст авторитетен, устаревший active не должен воскрешать звук.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `_ns_audio_apply_volume`, `_ns_audio_play`, `ns_audio_control_channels`, `ns_audio_pause`, `ns_v611_amb`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.music.stop.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `nier_audio.rpy:85`

**Native-вариант/действие:** SIMPLIFY. Восстановление уровня/миграция сохранения; native контекст авторитетен, устаревший active не должен воскрешать звук.

Пример использования в существующем контексте:

```renpy
ns_audio_restore()
```

## F043 — ns_gallery_bg_title — KEEP

Источник: `ns_background_gallery.rpy:4`.

```python
def ns_gallery_bg_title(key):
```

**Назначение и необходимость:** Человекочитаемые названия фоновых ресурсов; полезное чистое преобразование данных для галереи.

**Параметры:** `key` — Ключ ресурса/поля в соответствующем каталоге.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_background_gallery.rpy:30`

**Native-вариант/действие:** KEEP. Человекочитаемые названия фоновых ресурсов; полезное чистое преобразование данных для галереи.

Пример использования в существующем контексте:

```renpy
"static": [(ns_gallery_bg_title(key), "images/bg/" + key + ".jpg")
```

## F044 — ns_gallery_play_track — NATIVE

Источник: `ns_background_gallery.rpy:51`.

```python
def ns_gallery_play_track(track):
```

**Назначение и необходимость:** Только фиксированные аргументы play; перенести их в native Function/action после устранения конфликта состояния.

**Параметры:** `track` — Идентификатор трека OST.

**Зависимости:** `ns611_ost_path`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.music.play.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_background_gallery.rpy:167`

**Native-вариант/действие:** NATIVE. Только фиксированные аргументы play; перенести их в native Function/action после устранения конфликта состояния.

Пример использования в существующем контексте:

```renpy
action [Function(ns_gallery_play_track, track_id), SetScreenVariable("music_preview", track_id)]
```

## F045 — ns_gallery_resume_menu — NATIVE

Источник: `ns_background_gallery.rpy:56`.

```python
def ns_gallery_resume_menu():
```

**Назначение и необходимость:** Только play авторской темы с фиксированными fades; native action проще отдельной функции.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `nier_menu_music`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.music.play.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_background_gallery.rpy:72`

**Native-вариант/действие:** NATIVE. Только play авторской темы с фиксированными fades; native action проще отдельной функции.

Пример использования в существующем контексте:

```renpy
$ end_preview = [Function(ns_gallery_resume_menu), SetScreenVariable("music_preview", None)] if music_preview else []
```

## F046 — ns_reset_day1 — MERGE

Источник: `ns_day1_assets.rpy:99`.

```python
def ns_reset_day1():
```

**Назначение и необходимость:** Сброс текущей истории; объединить таблицу исходных значений с фактическим RC4 start, сохранив значения.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `store`

**Побочные эффекты:** store writes: ns_d1_cast, ns_d1_distances, ns_d1_music, ns_known_names, ns_revision_moods, ns_revision_positions; setattr: True; engine calls: не обнаружены.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `days/start.rpy:7`; `ns_day1.rpy:4`; `ns_v33_story.rpy:35`; `tests/ns_launch_smoke.rpy:392`; `tests/ns_launch_smoke.rpy:472`; всего 8 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** MERGE. Сброс текущей истории; объединить таблицу исходных значений с фактическим RC4 start, сохранив значения.

Пример использования в существующем контексте:

```renpy
$ ns_reset_day1()  # только начало новой истории; сбрасывает её флаги
```

## F047 — ns_d1_set_cast — MERGE

Источник: `ns_day1_assets.rpy:113`.

```python
def ns_d1_set_cast(people, transition=True):
```

**Назначение и необходимость:** Вторая схема расстановки; свести к одному batch/ручному механизму, сохранив совместимый вход legacy.

**Параметры:** `people` — Состав персонажей; у reveal — variadic ключи знакомств.; `transition` — Объект перехода или флаг перехода старого set_cast; смотреть сигнатуру и реализацию.

**Зависимости:** `ns_d1_sprite_sets`, `ns_middle`, `store`

**Побочные эффекты:** store writes: ns_d1_cast, ns_d1_distances; setattr: False; engine calls: renpy.hide, renpy.show, renpy.with_statement.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `ns_day1_assets.rpy:147`

**Native-вариант/действие:** MERGE. Вторая схема расстановки; свести к одному batch/ручному механизму, сохранив совместимый вход legacy.

Пример использования в существующем контексте:

```renpy
ns_d1_set_cast(people, transition=False)
```

## F048 — ns_d1_shot — REMOVE

Источник: `ns_day1_assets.rpy:126`.

```python
def ns_d1_shot(person, distance="middle", mood="neutral"):
```

**Назначение и необходимость:** Кандидат: активных ссылок не найдено. Удаление допустимо только после проверки генераторов, сериализованных ссылок и compatibility fixtures.

**Параметры:** `person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.; `distance` — far, middle или close.; `mood` — Эмоция/атрибут изображения.

**Зависимости:** `ns_close`, `ns_d1_sprite_sets`, `ns_far`, `ns_middle`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.show, renpy.with_statement.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** Нет явных текстовых ссылок.

**Native-вариант/действие:** REMOVE. Для REMOVE сначала проверить старые сохранения и генераторы; сейчас не удалено.

Пример использования в существующем контексте:

```renpy
$ ns_d1_shot("twob", "middle", "neutral")  # персонаж уже в ns_d1_cast
```

## F049 — ns_d1_expression — REMOVE

Источник: `ns_day1_assets.rpy:137`.

```python
def ns_d1_expression(person, mood):
```

**Назначение и необходимость:** Кандидат: активных ссылок не найдено; эмоции уже ставит общий stage. Удаление заблокировано до проверки совместимости.

**Параметры:** `person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.; `mood` — Эмоция/атрибут изображения.

**Зависимости:** `ns_d1_sprite_sets`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.get_attributes, renpy.show, renpy.with_statement.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** Нет явных текстовых ссылок.

**Native-вариант/действие:** REMOVE. Для REMOVE сначала проверить старые сохранения и генераторы; сейчас не удалено.

Пример использования в существующем контексте:

```renpy
$ ns_d1_expression("twob", "neutral")  # персонаж уже в кадре
```

## F050 — ns_d1_location — REMOVE

Источник: `ns_day1_assets.rpy:144`.

```python
def ns_d1_location(background, people, time=None):
```

**Назначение и необходимость:** Кандидат: активных ссылок не найдено; выполняет scene/show/set_cast с фиксированным dissolve. Сначала проверить legacy и генераторы.

**Параметры:** `background` — Ключ фона.; `people` — Состав персонажей; у reveal — variadic ключи знакомств.; `time` — Строка часов HUD.

**Зависимости:** `ns_d1_set_cast`, `store`

**Побочные эффекты:** store writes: ns_d1_time; setattr: False; engine calls: renpy.scene, renpy.show, renpy.with_statement.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** Нет явных текстовых ссылок.

**Native-вариант/действие:** REMOVE. Для REMOVE сначала проверить старые сохранения и генераторы; сейчас не удалено.

Пример использования в существующем контексте:

```renpy
$ ns_d1_location("bus", [], time="10:30")
```

## F051 — ns_d1_audio — LEGACY

Источник: `ns_day1_assets.rpy:152`.

```python
def ns_d1_audio(music, ambience, interior=False):
```

**Назначение и необходимость:** Вызывается старым ns_day1; не относится к текущему RC4, но ещё имеет активные текстовые зависимости.

**Параметры:** `music` — Ключ музыкального намерения либо None.; `ambience` — Ключ/путь окружения по контракту legacy-входа.; `interior` — Старый флаг выбора природы автобуса.

**Зависимости:** `ns611_ost_defaults`, `ns611_ost_path`, `ns_ambience_gain`, `ns_bus_exterior_gain`, `ns_bus_nature`, `ns_music_gain`, `store`

**Побочные эффекты:** store writes: ns_d1_music; setattr: False; engine calls: renpy.music.get_playing, renpy.music.play, renpy.music.stop.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_day1.rpy:16`; `ns_day1.rpy:73`; `ns_day1.rpy:177`; `ns_day1.rpy:273`; `ns_day1.rpy:361`; всего 29 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** LEGACY. Вызывается старым ns_day1; не относится к текущему RC4, но ещё имеет активные текстовые зависимости.

Пример использования в существующем контексте:

```renpy
$ ns_d1_audio(None, "ambiences/day_countryside_ambience", interior=True)
```

## F052 — ns_day_silence — SIMPLIFY

Источник: `ns_day_intro.rpy:6`.

```python
def ns_day_silence():
```

**Назначение и необходимость:** Остановка задействованных каналов перед заставкой; сохранить одну универсальную операцию и штатные stop.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `ns_audio_stop`, `store`

**Побочные эффекты:** store writes: ns_active_ambience_cue, ns_v611_last_underscore; setattr: False; engine calls: renpy.music.channel_defined.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `days/continued.rpy:54`; `ns_day_intro.rpy:97`; `tests/ns_launch_smoke.rpy:724`

**Native-вариант/действие:** SIMPLIFY. Остановка задействованных каналов перед заставкой; сохранить одну универсальную операцию и штатные stop.

Пример использования в существующем контексте:

```renpy
$ ns_day_silence()  # перед заставкой
```

## F053 — ns_day_title — KEEP

Источник: `ns_day_intro.rpy:14`.

```python
def ns_day_title(day):
```

**Назначение и необходимость:** Название дня с fallback; короткая общая таблица полезнее повторяющихся строк в сценарии.

**Параметры:** `day` — Номер дня.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_day_intro.rpy:70`

**Native-вариант/действие:** KEEP. Название дня с fallback; короткая общая таблица полезнее повторяющихся строк в сценарии.

Пример использования в существующем контексте:

```renpy
$ title = ns_day_title(1)
```

## F054 — ns_day_glitch_clock — KEEP

Источник: `ns_day_intro.rpy:22`.

```python
def ns_day_glitch_clock(trans, st, at):
```

**Назначение и необходимость:** Временная формула глитча заставки дня; не заменять согласованный эффект.

**Параметры:** `trans` — ATL Transform, который callback изменяет.; `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.get_renderer_info.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_day_intro.rpy:39`

**Native-вариант/действие:** KEEP. Временная формула глитча заставки дня; не заменять согласованный эффект.

Пример использования в существующем контексте:

```renpy
function ns_day_glitch_clock
```

## F055 — ns_name — KEEP

Источник: `ns_identity.rpy:12`.

```python
def ns_name(person):
```

**Назначение и необходимость:** Скрытое/известное имя по сохранённым знакомствам; самостоятельное правило истории.

**Параметры:** `person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.

**Зависимости:** `ns_character_names`, `ns_unknown_name`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_day1_assets.rpy:3`; `ns_day1_assets.rpy:4`; `ns_day1_assets.rpy:5`; `ns_day1_assets.rpy:6`; `ns_day1_assets.rpy:7`; всего 8 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** KEEP. Скрытое/известное имя по сохранённым знакомствам; самостоятельное правило истории.

Пример использования в существующем контексте:

```renpy
$ display_name = ns_name("twob")
```

## F056 — ns_reveal_name — KEEP

Источник: `ns_identity.rpy:17`.

```python
def ns_reveal_name(*people):
```

**Назначение и необходимость:** Rollback-aware запись знакомства копированием списка; сохранить сюжетный контракт.

**Параметры:** `people` — Состав персонажей; у reveal — variadic ключи знакомств.

**Зависимости:** `store`

**Побочные эффекты:** store writes: ns_known_names; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `days/day_01/002_v3p02.rpy:43`; `days/day_01/006_v3p05.rpy:32`; `days/day_01/006_v3p05.rpy:57`; `days/day_01/008_v3d100.rpy:103`; `days/day_01/008_v3d100.rpy:108`; всего 565 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** KEEP. Rollback-aware запись знакомства копированием списка; сохранить сюжетный контракт.

Пример использования в существующем контексте:

```renpy
$ ns_reveal_name("twob", "nines")
```

## F057 — ns_unknown_name_frame — KEEP

Источник: `ns_identity.rpy:20`.

```python
def ns_unknown_name_frame(st, at):
```

**Назначение и необходимость:** Кадр редактированного имени и кратких символов; нужен художественный renderer.

**Параметры:** `st` — Время показа текущего displayable/transform в секундах.; `at` — Время анимации в секундах; не сохраняемый сюжетный таймер.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_identity.rpy:39`

**Native-вариант/действие:** KEEP. Кадр редактированного имени и кратких символов; нужен художественный renderer.

Пример использования в существующем контексте:

```renpy
return DynamicDisplayable(ns_unknown_name_frame)
```

## F058 — ns_unknown_name_displayable — NATIVE

Источник: `ns_identity.rpy:38`.

```python
def ns_unknown_name_displayable():
```

**Назначение и необходимость:** Обёртка без параметров над DynamicDisplayable; native выражение в screen проще.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `ns_unknown_name_frame`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `nier_interface.rpy:175`

**Native-вариант/действие:** NATIVE. Обёртка без параметров над DynamicDisplayable; native выражение в screen проще.

Пример использования в существующем контексте:

```renpy
add ns_unknown_name_displayable()  # внутри name box screen
```

## F059 — ns_revision_stage — SIMPLIFY

Источник: `ns_revision_stage.rpy:20`.

```python
def ns_revision_stage(operations, transition=Dissolve(0.55)):
```

**Назначение и необходимость:** Пакетная постановка и необязательная авторасстановка; убрать ограничение 3, уважать manual ATL/zorder и native scene list.

**Параметры:** `operations` — Список пакетных операций bg/show/hide/emotion.; `transition` — Объект перехода или флаг перехода старого set_cast; смотреть сигнатуру и реализацию.

**Зависимости:** `config`, `ns_middle`, `ns_revision_slide`, `store`

**Побочные эффекты:** store writes: ns_d1_cast, ns_d1_distances, ns_revision_moods, ns_revision_positions; setattr: False; engine calls: renpy.hide, renpy.scene, renpy.show, renpy.with_statement.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `ns_day1.rpy:18`; `ns_day1.rpy:75`; `ns_day1.rpy:86`; `ns_day1.rpy:88`; `ns_day1.rpy:96`; всего 384 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Пакетная постановка и необязательная авторасстановка; убрать ограничение 3, уважать manual ATL/zorder и native scene list.

Пример использования в существующем контексте:

```renpy
$ ns_revision_stage([("show", "twob", "v33_idle_neutral", .5)], Dissolve(.55))
```

## F060 — ns_sprite_tag — KEEP

Источник: `ns_sprite_integration.rpy:15`.

```python
def ns_sprite_tag(who, pose, emotion, calm=False):
```

**Назначение и необходимость:** Единый формат атрибутов спрайта/calm; используется интеграцией и превью.

**Параметры:** `who` — Ключ персонажа/отображаемое имя по контексту.; `pose` — Ключ позы из каталога.; `emotion` — Эмоция из каталога анимации.; `calm` — Безветренный вариант.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_sprite_integration.rpy:30`; `ns_sprite_integration.rpy:50`

**Native-вариант/действие:** KEEP. Единый формат атрибутов спрайта/calm; используется интеграцией и превью.

Пример использования в существующем контексте:

```renpy
$ image_tag = ns_sprite_tag("2b", "idle", "neutral", calm=True)
```

## F061 — ns_sprite_story_tags — KEEP

Источник: `ns_sprite_integration.rpy:18`.

```python
def ns_sprite_story_tags(person, mood):
```

**Назначение и необходимость:** Сопоставление сюжетных эмоций каталогу анимации; это нужная адаптация реальных исходных материалов.

**Параметры:** `person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.; `mood` — Эмоция/атрибут изображения.

**Зависимости:** `ns_sprite_catalog`, `ns_sprite_story_cast`, `ns_sprite_story_emotion_aliases`, `ns_sprite_tag`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_sprite_integration.rpy:37`

**Native-вариант/действие:** KEEP. Сопоставление сюжетных эмоций каталогу анимации; это нужная адаптация реальных исходных материалов.

Пример использования в существующем контексте:

```renpy
ns_anim_tags = ns_sprite_story_tags(ns_anim_person, ns_anim_mood)
```

## F062 — ns_v33_reset — MERGE

Источник: `ns_v33_runtime.rpy:17`.

```python
def ns_v33_reset():
```

**Назначение и необходимость:** Общий reset используется текущим start и legacy; разделить актуальную таблицу состояния и совместимые старые входы.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `ns_v33_variables`, `store`

**Побочные эффекты:** store writes: ns_v33_background, ns_v33_cg, ns_v33_choice, ns_v33_day, ns_v33_finished, ns_v33_track; setattr: True; engine calls: renpy.music.stop.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `days/start.rpy:8`; `ns_v33_story.rpy:36`; `tests/ns_launch_smoke.rpy:393`; `tests/ns_launch_smoke.rpy:473`; `tests/ns_launch_smoke.rpy:521`; всего 7 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** MERGE. Общий reset используется текущим start и legacy; разделить актуальную таблицу состояния и совместимые старые входы.

Пример использования в существующем контексте:

```renpy
$ ns_v33_reset()
```

## F063 — ns_v33_scene_music — LEGACY

Источник: `ns_v33_runtime.rpy:28`.

```python
def ns_v33_scene_music(ident):
```

**Назначение и необходимость:** Музыкальная политика старых ns33-сцен; не удалять, пока их сохранения/метки поддерживаются.

**Параметры:** `ident` — Идентификатор сцены в таблице метаданных.

**Зависимости:** `ns_v33_meta`, `ns_v33_play_track`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_v33_story.rpy:43`; `ns_v33_story.rpy:74`; `ns_v33_story.rpy:95`; `ns_v33_story.rpy:132`; `ns_v33_story.rpy:158`; всего 73 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** LEGACY. Музыкальная политика старых ns33-сцен; не удалять, пока их сохранения/метки поддерживаются.

Пример использования в существующем контексте:

```renpy
$ ns_v33_scene_music("V3P00")
```

## F064 — ns_v33_play_track — LEGACY

Источник: `ns_v33_runtime.rpy:36`.

```python
def ns_v33_play_track(track):
```

**Назначение и необходимость:** Проигрыватель старых ns33-сцен со своим track marker; изолировать от текущего RC4.

**Параметры:** `track` — Идентификатор трека OST.

**Зависимости:** `ns611_ost_path`, `store`

**Побочные эффекты:** store writes: ns_v33_track; setattr: False; engine calls: renpy.music.play, renpy.music.stop.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_v33_runtime.rpy:34`; `ns_v33_runtime.rpy:49`; `ns_v33_runtime.rpy:51`

**Native-вариант/действие:** LEGACY. Проигрыватель старых ns33-сцен со своим track marker; изолировать от текущего RC4.

Пример использования в существующем контексте:

```renpy
ns_v33_play_track(track)
```

## F065 — ns_v33_music_cue — LEGACY

Источник: `ns_v33_runtime.rpy:45`.

```python
def ns_v33_music_cue(cue):
```

**Назначение и необходимость:** Старое сопоставление музыкальных указаний; имеются вызовы внутри legacy-истории.

**Параметры:** `cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.

**Зависимости:** `ns_v33_play_track`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_v33_story.rpy:1306`; `ns_v33_story.rpy:1312`; `ns_v33_story.rpy:3244`; `ns_v33_story.rpy:3247`; `ns_v33_story.rpy:3441`; всего 8 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** LEGACY. Старое сопоставление музыкальных указаний; имеются вызовы внутри legacy-истории.

Пример использования в существующем контексте:

```renpy
$ ns_v33_music_cue("dev_duo_demo")
```

## F066 — ns_v33_bg — LEGACY

Источник: `ns_v33_runtime.rpy:53`.

```python
def ns_v33_bg(bg):
```

**Назначение и необходимость:** Старые ns33-фоны с автоматическим окружением; нельзя удалить по номеру версии.

**Параметры:** `bg` — Ключ старого фона.

**Зависимости:** `ns_bus_exterior_gain`, `ns_bus_nature`, `ns_pioneer_chatter`, `ns_revision_stage`, `ns_room_ambience`, `ns_v33_effect`, `store`

**Побочные эффекты:** store writes: ns_v33_background, ns_v33_cg; setattr: False; engine calls: renpy.music.get_playing, renpy.music.play, renpy.music.stop.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `ns_v33_story.rpy:51`; `ns_v33_story.rpy:61`; `ns_v33_story.rpy:76`; `ns_v33_story.rpy:97`; `ns_v33_story.rpy:134`; всего 81 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** LEGACY. Старые ns33-фоны с автоматическим окружением; нельзя удалить по номеру версии.

Пример использования в существующем контексте:

```renpy
$ ns_v33_bg("ext_square_sunset")
```

## F067 — ns_v33_show — SIMPLIFY

Источник: `ns_v33_runtime.rpy:88`.

```python
def ns_v33_show(person, mood, position):
```

**Назначение и необходимость:** Текущий RC4 использует этот вход для спрайтов; имя v33 не делает его устаревшим. Сохранить совместимость, добавить ручные native параметры.

**Параметры:** `person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.; `mood` — Эмоция/атрибут изображения.; `position` — left/right/center у ns_v33_show.

**Зависимости:** `ns_revision_stage`, `ns_v33_cast_map`, `store`

**Побочные эффекты:** store writes: ns_d1_cast, ns_revision_moods, ns_revision_positions; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `days/day_01/002_v3p02.rpy:27`; `days/day_01/003_v3p03a.rpy:8`; `days/day_01/003_v3p03a.rpy:25`; `days/day_01/004_v3p03b.rpy:8`; `days/day_01/005_v3p04.rpy:13`; всего 197 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Текущий RC4 использует этот вход для спрайтов; имя v33 не делает его устаревшим. Сохранить совместимость, добавить ручные native параметры.

Пример использования в существующем контексте:

```renpy
$ ns_v33_show("b2", "idle_neutral", "center")
```

## F068 — ns_v33_hide — SIMPLIFY

Источник: `ns_v33_runtime.rpy:99`.

```python
def ns_v33_hide(person):
```

**Назначение и необходимость:** Текущий RC4 скрывает через него персонажей; совместить корректный CG-состав с native hide.

**Параметры:** `person` — Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.

**Зависимости:** `ns_revision_stage`, `ns_v33_cast_map`, `store`

**Побочные эффекты:** store writes: ns_d1_cast; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `days/day_01/003_v3p03a.rpy:14`; `days/day_01/003_v3p03a.rpy:62`; `days/day_01/004_v3p03b.rpy:46`; `days/day_01/005_v3p04.rpy:32`; `days/day_01/005_v3p04.rpy:56`; всего 111 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Текущий RC4 скрывает через него персонажей; совместить корректный CG-состав с native hide.

Пример использования в существующем контексте:

```renpy
$ ns_v33_hide("b2")
```

## F069 — ns_v33_show_cg — LEGACY

Источник: `ns_v33_runtime.rpy:106`.

```python
def ns_v33_show_cg(cg):
```

**Назначение и необходимость:** Чёрная заглушка/эффекты старого ns33-CG; используется legacy, не подменять текущий анимированный путь.

**Параметры:** `cg` — Ключ CG или OFF.

**Зависимости:** `ns_revision_stage`, `ns_v33_effect`, `store`

**Побочные эффекты:** store writes: ns_v33_cg; setattr: False; engine calls: renpy.scene, renpy.show, renpy.with_statement.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `ns_v33_story.rpy:1936`; `ns_v33_story.rpy:1946`; `ns_v33_story.rpy:2566`; `ns_v33_story.rpy:2568`; `ns_v33_story.rpy:2820`; всего 18 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** LEGACY. Чёрная заглушка/эффекты старого ns33-CG; используется legacy, не подменять текущий анимированный путь.

Пример использования в существующем контексте:

```renpy
$ ns_v33_show_cg("cg_21o_book_repair")
```

## F070 — ns_v33_effect — LEGACY

Источник: `ns_v33_runtime.rpy:121`.

```python
def ns_v33_effect(name):
```

**Назначение и необходимость:** Эффекты старых ns33-сцен; native sound можно применять после изоляции legacy, не менять их уровень заранее.

**Параметры:** `name` — Имя поля/экранной сущности для диагностики.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.music.play.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `ns_v33_runtime.rpy:86`; `ns_v33_runtime.rpy:117`; `ns_v33_runtime.rpy:119`

**Native-вариант/действие:** LEGACY. Эффекты старых ns33-сцен; native sound можно применять после изоляции legacy, не менять их уровень заранее.

Пример использования в существующем контексте:

```renpy
ns_v33_effect("page_turn")
```

## F071 — ns_v611_cg_transition — NATIVE

Источник: `ns_v611_runtime.rpy:9`.

```python
def ns_v611_cg_transition():
```

**Назначение и необходимость:** Возвращает единственный Dissolve(.75); заменить явным стандартным объектом без дополнительной функции.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.

**Вызывающие компоненты:** `ns_v611_runtime.rpy:98`

**Native-вариант/действие:** NATIVE. Возвращает единственный Dissolve(.75); заменить явным стандартным объектом без дополнительной функции.

Пример использования в существующем контексте:

```renpy
transition = ns_v611_cg_transition()
```

## F072 — ns_v611_bg — SIMPLIFY

Источник: `ns_v611_runtime.rpy:12`.

```python
def ns_v611_bg(key, mode, keep_cast=False):
```

**Назначение и необходимость:** Актуальная смена локации; выбирать реальный native transition, сохранять keep_cast и синхронизировать акустику источников.

**Параметры:** `key` — Ключ ресурса/поля в соответствующем каталоге.; `mode` — Строка перехода текущего API; сейчас игнорируется — подтверждённый дефект.; `keep_cast` — Сохранить персонажей при смене фона.

**Зависимости:** `ns_revision_stage`, `ns_room_ambience`, `ns_v611_backgrounds`, `store`

**Побочные эффекты:** store writes: ns_v33_background, ns_v33_cg; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `days/day_01/001_v3p01.rpy:22`; `days/day_01/001_v3p01.rpy:77`; `days/day_01/002_v3p02.rpy:6`; `days/day_01/003_v3p03a.rpy:6`; `days/day_01/003_v3p03a.rpy:15`; всего 92 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Актуальная смена локации; выбирать реальный native transition, сохранять keep_cast и синхронизировать акустику источников.

Пример использования в существующем контексте:

```renpy
$ ns_v611_bg("ext_camp_entrance_day", "dissolve", keep_cast=False)
```

## F073 — ns_v611_reveal_opening — KEEP

Источник: `ns_v611_runtime.rpy:23`.

```python
def ns_v611_reveal_opening():
```

**Назначение и необходимость:** Отложенное первое открытие .76 секунды после меню; имеет конкретное назначение в согласованной постановке.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `store`

**Побочные эффекты:** store writes: ns_v611_first_bg; setattr: False; engine calls: renpy.with_statement.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** `days/prologue/001_v3p00.rpy:19`

**Native-вариант/действие:** KEEP. Отложенное первое открытие .76 секунды после меню; имеет конкретное назначение в согласованной постановке.

Пример использования в существующем контексте:

```renpy
$ ns_v611_reveal_opening()
```

## F074 — ns_v611_amb — SIMPLIFY

Источник: `ns_v611_runtime.rpy:28`.

```python
def ns_v611_amb(cue, volume=1.0, fadein=.9, fadeout=None, loop=True, restart=False, crowd_volume=None):
```

**Назначение и необходимость:** Составное окружение, библиотечная калибровка и акустика; универсальные параметры полезны, state mirrors не нужны.

**Параметры:** `cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `fadein` — Время нарастания в секундах.; `fadeout` — Время затухания в секундах.; `loop` — Повторять запись.; `restart` — Принудительно начать заново.; `crowd_volume` — Независимый множитель пионеров.

**Зависимости:** `_ns_audio_number`, `_ns_audio_options`, `_ns_audio_play`, `_ns_audio_resolve`, `ns_audio_stop`, `ns_audio_volume`, `ns_pioneer_chatter`, `ns_v611_amb_gains`, `ns_v611_ambience_files`, `store`

**Побочные эффекты:** store writes: ns_active_ambience_cue; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `days/day_01/001_v3p01.rpy:23`; `days/day_01/001_v3p01.rpy:78`; `days/day_01/002_v3p02.rpy:7`; `days/day_01/003_v3p03a.rpy:7`; `days/day_01/003_v3p03a.rpy:16`; всего 75 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Составное окружение, библиотечная калибровка и акустика; универсальные параметры полезны, state mirrors не нужны.

Пример использования в существующем контексте:

```renpy
$ ns_v611_amb("ns_amb_bus", volume=.30, fadein=1.0)
```

## F075 — ns_v611_music — SIMPLIFY

Источник: `ns_v611_runtime.rpy:51`.

```python
def ns_v611_music(cue, direction=None, volume=1.0, fadein=None, fadeout=None, loop=False, restart=False):
```

**Назначение и необходимость:** Подбор OST по сцене и однократное музыкальное намерение; отделить это от native состояния и сохранить музыкальные паузы.

**Параметры:** `cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `direction` — Старый музыкальный аргумент вида fadein 2 или fadeout 2.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `fadein` — Время нарастания в секундах.; `fadeout` — Время затухания в секундах.; `loop` — Повторять запись.; `restart` — Принудительно начать заново.

**Зависимости:** `_ns_audio_number`, `_ns_audio_options`, `_ns_audio_play`, `_ns_audio_resolve`, `ns611_ost_defaults`, `ns611_ost_path`, `ns611_ost_scenes`, `ns_audio_stop`, `ns_audio_string`, `ns_audio_volume`, `ns_v611_music_gains`, `store`

**Побочные эффекты:** store writes: ns_v611_last_underscore; setattr: False; engine calls: renpy.music.get_playing.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `days/day_01/001_v3p01.rpy:24`; `days/day_01/002_v3p02.rpy:8`; `days/day_01/008_v3d100.rpy:8`; `days/day_01/010_v3d102.rpy:8`; `days/day_01/011_v3d103.rpy:8`; всего 26 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Подбор OST по сцене и однократное музыкальное намерение; отделить это от native состояния и сохранить музыкальные паузы.

Пример использования в существующем контексте:

```renpy
$ ns_v611_music("my_daily_life", volume=.50, loop=False)
```

## F076 — ns_v611_sfx — NATIVE

Источник: `ns_v611_runtime.rpy:89`.

```python
def ns_v611_sfx(cue, volume=1.0, fadein=0, fadeout=0, loop=False, restart=True):
```

**Назначение и необходимость:** Обычные эффекты мигрировать на native play sound с теми же калибровкой и fades; старый параметризованный вход временно сохранить.

**Параметры:** `cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `volume` — Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.; `fadein` — Время нарастания в секундах.; `fadeout` — Время затухания в секундах.; `loop` — Повторять запись.; `restart` — Принудительно начать заново.

**Зависимости:** `_ns_audio_options`, `_ns_audio_play`, `_ns_audio_resolve`, `ns_audio_stop`, `ns_v611_sfx_files`, `ns_v611_sfx_gains`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.

**Вызывающие компоненты:** `days/day_01/005_v3p04.rpy:71`; `days/day_01/006_v3p05.rpy:60`; `days/day_01/010_v3d102.rpy:131`; `days/day_01/015_v3d1b2.rpy:20`; `days/day_01/015_v3d1b2.rpy:155`

**Native-вариант/действие:** NATIVE. Обычные эффекты мигрировать на native play sound с теми же калибровкой и fades; старый параметризованный вход временно сохранить.

Пример использования в существующем контексте:

```renpy
$ ns_v611_sfx("sfx_knock_door7_polite", volume=.25)
```

## F077 — ns_v611_cg — LEGACY

Источник: `ns_v611_runtime.rpy:97`.

```python
def ns_v611_cg(cue, mode):
```

**Назначение и необходимость:** Сейчас нет активных вызовов, но ТЗ требует исправить контракт mode. Сохранить совместимый вход и общую логику переходов, не создавать второй renderer.

**Параметры:** `cue` — Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.; `mode` — Строка перехода текущего API; сейчас игнорируется — подтверждённый дефект.

**Зависимости:** `ns_revision_stage`, `ns_v611_cg_files`, `ns_v611_cg_transition`, `store`

**Побочные эффекты:** store writes: ns_v33_cg; setattr: False; engine calls: renpy.easy.displayable, renpy.scene, renpy.show, renpy.with_statement.

**Сохранения/rollback:** Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.

**Вызывающие компоненты:** Нет явных текстовых ссылок.

**Native-вариант/действие:** LEGACY. Сейчас нет активных вызовов, но ТЗ требует исправить контракт mode. Сохранить совместимый вход и общую логику переходов, не создавать второй renderer.

Пример использования в существующем контексте:

```renpy
$ ns_v611_cg("cg_v6_dev_campfire_story", "dissolve")
$ ns_v611_cg("OFF", "dissolve")
```

## F078 — ns_launch_error — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:10`.

```python
def ns_launch_error(short, full, traceback_fn):
```

**Назначение и необходимость:** Проверка ns_launch_error: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `short` — Краткое описание исключения.; `full` — Полный traceback.; `traceback_fn` — Функция получения traceback.

**Зависимости:** `ns_launch_dir`, `ns_launch_json`, `ns_launch_os`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:14`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_error: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
config.exception_handler = ns_launch_error
```

## F079 — ns_launch_button — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:16`.

```python
def ns_launch_button(screen_name, widget):
```

**Назначение и необходимость:** Проверка ns_launch_button: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `screen_name` — Имя проверяемого экрана.; `widget` — ID проверяемого виджета.

**Зависимости:** `contains`, `find`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.get_screen, renpy.get_widget.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:34`; `tests/ns_launch_smoke.rpy:136`; `tests/ns_launch_smoke.rpy:155`; `tests/ns_launch_smoke.rpy:161`; `tests/ns_launch_smoke.rpy:177`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_button: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
button = ns_launch_button(screen_name, widget)
```

## F080 — ns_launch_button.contains — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:20`.

```python
def contains(displayable):
```

**Назначение и необходимость:** Проверка contains: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `displayable` — Проверяемый узел дерева отображения.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `ns_v33_runtime.rpy:46`; `tests/ns_launch_smoke.rpy:23`

**Native-вариант/действие:** SIMPLIFY. Проверка contains: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
if isinstance(displayable, renpy.display.behavior.Button) and contains(displayable):
```

## F081 — ns_launch_button.find — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:22`.

```python
def find(displayable):
```

**Назначение и необходимость:** Проверка find: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `displayable` — Проверяемый узел дерева отображения.

**Зависимости:** `contains`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:29`

**Native-вариант/действие:** SIMPLIFY. Проверка find: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
button = find(screen)
```

## F082 — ns_launch_press — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:33`.

```python
def ns_launch_press(screen_name, widget):
```

**Назначение и необходимость:** Проверка ns_launch_press: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `screen_name` — Имя проверяемого экрана.; `widget` — ID проверяемого виджета.

**Зависимости:** `ns_launch_button`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.display.screen.pop_current_screen, renpy.display.screen.push_current_screen, renpy.get_screen, renpy.run.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:63`; `tests/ns_launch_smoke.rpy:68`; `tests/ns_launch_smoke.rpy:71`; `tests/ns_launch_smoke.rpy:75`; `tests/ns_launch_smoke.rpy:78`; всего 28 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_press: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
ns_launch_press(menu, "nier_gallery_button")
```

## F083 — ns_launch_state — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:42`.

```python
def ns_launch_state(screen_name, **expected):
```

**Назначение и необходимость:** Проверка ns_launch_state: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `screen_name` — Имя проверяемого экрана.; `expected` — Ожидаемые поля scope экрана.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.get_screen.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:65`; `tests/ns_launch_smoke.rpy:70`; `tests/ns_launch_smoke.rpy:73`; `tests/ns_launch_smoke.rpy:77`; `tests/ns_launch_smoke.rpy:80`; всего 20 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_state: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
ns_launch_state(gallery, category="static", picture=0)
```

## F084 — ns_launch_capture — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:47`.

```python
def ns_launch_capture(name):
```

**Назначение и необходимость:** Проверка ns_launch_capture: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `name` — Имя поля/экранной сущности для диагностики.

**Зависимости:** `ns_launch_dir`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.screenshot.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:57`; `tests/ns_launch_smoke.rpy:60`; `tests/ns_launch_smoke.rpy:67`; `tests/ns_launch_smoke.rpy:74`; `tests/ns_launch_smoke.rpy:88`; всего 37 текстовых ссылок, полный список в function_inventory.json.

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_capture: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
ns_launch_capture("intro")
```

## F085 — ns_launch_step — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:50`.

```python
def ns_launch_step(step):
```

**Назначение и необходимость:** Проверка ns_launch_step: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `step` — Шаг автомата проверки.

**Зависимости:** `NsAnimatedCg`, `nier_menu_music`, `ns611_ost_path`, `ns_background_gallery_items`, `ns_cg_gallery_items`, `ns_launch_button`, `ns_launch_capture`, `ns_launch_first_dialogue_seen`, `ns_launch_original_sprite_fx`, `ns_launch_press`, `ns_launch_state`, `ns_v33_credits`, `ns_v611_first_bg`, `ns_v611_scene`, `persistent`, `store`

**Побочные эффекты:** store writes: min, ns_launch_first_dialogue_seen, ns_launch_original_min, ns_launch_original_sprite_fx; setattr: False; engine calls: renpy.get_screen, renpy.hide_screen, renpy.jump, renpy.loadable, renpy.music.get_playing, renpy.save_persistent.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:329`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_step: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
timer 0.85 repeat True action Function(ns_launch_step, step)
```

## F086 — ns_launch_fast_story — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:215`.

```python
def ns_launch_fast_story():
```

**Назначение и необходимость:** Проверка ns_launch_fast_story: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `NsLaunchStoryHooks`, `capture_background`, `config`, `ns_launch_choose_first`, `ns_v611_bg`, `store`

**Побочные эффекты:** store writes: ns_launch_prologue_bgs, ns_launch_story_choices, ns_v611_bg; setattr: False; engine calls: renpy.jump.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:304`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_fast_story: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
$ ns_launch_fast_story()
```

## F087 — ns_launch_fast_story.capture_background — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:220`.

```python
def capture_background(key, mode, keep_cast=False):
```

**Назначение и необходимость:** Проверка capture_background: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `key` — Ключ ресурса/поля в соответствующем каталоге.; `mode` — Строка перехода текущего API; сейчас игнорируется — подтверждённый дефект.; `keep_cast` — Сохранить персонажей при смене фона.

**Зависимости:** `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:225`

**Native-вариант/действие:** SIMPLIFY. Проверка capture_background: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
store.ns_v611_bg = capture_background
```

## F088 — ns_launch_choose_first — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:240`.

```python
def ns_launch_choose_first(items, *args, **kwargs):
```

**Назначение и необходимость:** Проверка ns_launch_choose_first: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `items` — Варианты меню Ren’Py.; `args` — Позиционные аргументы движка/проверки.; `kwargs` — Именованные аргументы движка или вызывающего компонента.

**Зависимости:** `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.python.py_eval.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:234`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_choose_first: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
renpy.exports.menu = ns_launch_choose_first
```

## F089 — ns_launch_check_day — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:366`.

```python
def ns_launch_check_day():
```

**Назначение и необходимость:** Проверка ns_launch_check_day: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `ns_launch_capture`, `store`

**Побочные эффекты:** store writes: ns_launch_day_captured; setattr: False; engine calls: renpy.get_screen, renpy.music.is_playing.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:376`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_launch_check_day: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
timer .7 repeat True action Function(ns_launch_check_day)
```

## F090 — ns_transition_capture — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:382`.

```python
def ns_transition_capture():
```

**Назначение и необходимость:** Проверка ns_transition_capture: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `ns_launch_capture`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:388`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_transition_capture: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
timer .25 repeat True action Function(ns_transition_capture)
```

## F091 — ns_gate_capture_say — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:452`.

```python
def ns_gate_capture_say(who, what, *args, **kwargs):
```

**Назначение и необходимость:** Проверка ns_gate_capture_say: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `who` — Ключ персонажа/отображаемое имя по контексту.; `what` — Текст реплики.; `args` — Позиционные аргументы движка/проверки.; `kwargs` — Именованные аргументы движка или вызывающего компонента.

**Зависимости:** `ns_launch_capture`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.pause, renpy.showing.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:479`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_gate_capture_say: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
$ renpy.exports.say = ns_gate_capture_say
```

## F092 — ns_route_say — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:493`.

```python
def ns_route_say(who, what, *args, **kwargs):
```

**Назначение и необходимость:** Проверка ns_route_say: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `who` — Ключ персонажа/отображаемое имя по контексту.; `what` — Текст реплики.; `args` — Позиционные аргументы движка/проверки.; `kwargs` — Именованные аргументы движка или вызывающего компонента.

**Зависимости:** `ns_launch_capture`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.pause, renpy.showing.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:527`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_route_say: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
$ renpy.exports.say = ns_route_say
```

## F093 — ns_evening_say — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:547`.

```python
def ns_evening_say(who, what, *args, **kwargs):
```

**Назначение и необходимость:** Проверка ns_evening_say: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `who` — Ключ персонажа/отображаемое имя по контексту.; `what` — Текст реплики.; `args` — Позиционные аргументы движка/проверки.; `kwargs` — Именованные аргументы движка или вызывающего компонента.

**Зависимости:** `ns_launch_capture`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.pause.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:564`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_evening_say: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
$ renpy.exports.say = ns_evening_say
```

## F094 — ns_rc4_choose — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:610`.

```python
def ns_rc4_choose(items, *args, **kwargs):
```

**Назначение и необходимость:** Проверка ns_rc4_choose: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `items` — Варианты меню Ren’Py.; `args` — Позиционные аргументы движка/проверки.; `kwargs` — Именованные аргументы движка или вызывающего компонента.

**Зависимости:** `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.python.py_eval.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:648`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_rc4_choose: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
renpy.exports.menu = ns_rc4_choose
```

## F095 — ns_rc4_end_check — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:618`.

```python
def ns_rc4_end_check():
```

**Назначение и необходимость:** Проверка ns_rc4_end_check: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `ns_launch_capture`, `ns_launch_dir`, `ns_launch_json`, `store`

**Побочные эффекты:** store writes: ns_rc4_card_seen; setattr: False; engine calls: renpy.get_screen, renpy.has_label, renpy.music.is_playing, renpy.quit.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:635`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_rc4_end_check: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
timer .6 repeat True action Function(ns_rc4_end_check)
```

## F096 — ns_rc4_review_tick — SIMPLIFY

Источник: `tests/ns_launch_smoke.rpy:677`.

```python
def ns_rc4_review_tick():
```

**Назначение и необходимость:** Проверка ns_rc4_review_tick: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `ns_launch_capture`, `ns_launch_dir`, `ns_launch_json`, `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.get_screen, renpy.quit.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_launch_smoke.rpy:691`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_rc4_review_tick: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
timer .75 repeat True action Function(ns_rc4_review_tick)
```

## F097 — ns_test_crash — SIMPLIFY

Источник: `tests/ns_selftest.rpy:20`.

```python
def ns_test_crash(short, full, traceback_fn):
```

**Назначение и необходимость:** Проверка ns_test_crash: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `short` — Краткое описание исключения.; `full` — Полный traceback.; `traceback_fn` — Функция получения traceback.

**Зависимости:** `store`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_selftest.rpy:28`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_test_crash: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
config.exception_handler = ns_test_crash
```

## F098 — ns_test_static — SIMPLIFY

Источник: `tests/ns_selftest.rpy:45`.

```python
def ns_test_static():
```

**Назначение и необходимость:** Проверка ns_test_static: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.game.script.namemap.values.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_selftest.rpy:159`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_test_static: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
n, probs = ns_test_static()
```

## F099 — ns_test_assets — SIMPLIFY

Источник: `tests/ns_selftest.rpy:82`.

```python
def ns_test_assets():
```

**Назначение и необходимость:** Проверка ns_test_assets: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** Нет пользовательских параметров.

**Зависимости:** `nier_menu_music`, `ns_d1_bg_files`, `ns_d1_emotion_names`, `ns_d1_sprite_sets`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.file, renpy.loadable.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_selftest.rpy:161`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_test_assets: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
report["assets"] = ns_test_assets()
```

## F100 — ns_test_menu — SIMPLIFY

Источник: `tests/ns_selftest.rpy:117`.

```python
def ns_test_menu(items):
```

**Назначение и необходимость:** Проверка ns_test_menu: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `items` — Варианты меню Ren’Py.

**Зависимости:** `ns_test_menu_script`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_selftest.rpy:167`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_test_menu: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
store.menu = ns_test_menu
```

## F101 — ns_test_route — SIMPLIFY

Источник: `tests/ns_selftest.rpy:123`.

```python
def ns_test_route(label, picks):
```

**Назначение и необходимость:** Проверка ns_test_route: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `label` — Метка проверяемой истории.; `picks` — План ответов на выборы.

**Зависимости:** `ns_test_menu_script`, `ns_test_music_log`, `store`

**Побочные эффекты:** store writes: ns_test_current, ns_test_reached_end; setattr: False; engine calls: renpy.call_in_new_context, renpy.music.get_playing.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_selftest.rpy:178`; `tests/ns_selftest.rpy:184`; `tests/ns_selftest.rpy:186`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_test_route: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
report["routes"].append(ns_test_route("ns_prologue", [0, 0]))
```

## F102 — ns_test_screen — SIMPLIFY

Источник: `tests/ns_selftest.rpy:144`.

```python
def ns_test_screen(name, *args):
```

**Назначение и необходимость:** Проверка ns_test_screen: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `name` — Имя поля/экранной сущности для диагностики.; `args` — Позиционные аргументы движка/проверки.

**Зависимости:** Прямых пользовательских зависимостей не найдено.

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: renpy.hide_screen, renpy.pause, renpy.show_screen.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_selftest.rpy:196`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_test_screen: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
err = ns_test_screen(scr, *args)
```

## F103 — ns_rec_play — SIMPLIFY

Источник: `tests/ns_selftest.rpy:170`.

```python
def ns_rec_play(filenames, channel="music", *a, **k):
```

**Назначение и необходимость:** Проверка ns_rec_play: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

**Параметры:** `filenames` — Файл или список файлов native play.; `channel` — Имя существующего звукового канала.; `a` — Позиционные аргументы исходного play.; `k` — Именованные аргументы исходного play.

**Зависимости:** `ns_test_music_log`

**Побочные эффекты:** store writes: не обнаружены; setattr: False; engine calls: не обнаружены.

**Сохранения/rollback:** Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.

**Вызывающие компоненты:** `tests/ns_selftest.rpy:175`

**Native-вариант/действие:** SIMPLIFY. Проверка ns_rec_play: сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.

Пример использования в существующем контексте:

```renpy
renpy.music.play = ns_rec_play
```
