from pathlib import Path
import json,re,ast,builtins,collections,sys
OUT=Path(sys.argv[1]).resolve()
DOCS=Path(sys.argv[2]).resolve()
data=json.loads((OUT/'inventory.json').read_text(encoding='utf-8'))
meta={
'ns_continued_glitch_clock':('KEEP','Постоянный глитч завершающей заставки; ATL callback нужен для согласованного эффекта.'),
'ns_room_ambience':('SIMPLIFY','Применение акустики при смене локации; учитывать метаданные источника вместо безусловного int_.'),
'nier_sync_audio':('SIMPLIFY','Привязка приватных микшеров и возврат прежних уровней; сохранить lifecycle, сократить повторную работу.'),
'ns_restore_audio_after_load':('MERGE','Проверка активности и вызов восстановления; объединить с уже существующим after-load входом без нового callback.'),
'nier_sync_interface':('SIMPLIFY','Выбор вариантов экранов, курсора и микшеров; обновлять только фактически изменившееся состояние.'),
'nier_enter_interface':('KEEP','Вход в интерфейс мода с сохранением прежнего game menu и мыши; реальная граница интеграции.'),
'nier_leave_interface':('KEEP','Возврат интерфейса и звука оригинальной игры; отдельная явная граница выхода полезна.'),
'nier_prepare_say':('KEEP','Копия widget_properties перед стилями диалога: защищает оригинальные Character от мутации.'),
'nier_after_load_interface':('SIMPLIFY','Существующий callback загрузки: восстановление маршрутизации и интерфейса; сохранить единственную точку входа.'),
'nier_signal_clock':('KEEP','Передача времени шейдеру главного меню; стандартный ATL function callback.'),
'NsSpriteIdle.__init__':('KEEP','Создание анимированного спрайта по подготовленным кадрам без замены художественного результата.'),
'NsSpriteIdle.visit':('KEEP','Протокол предсказания Displayable; отсутствие текстовых вызовов не означает неиспользуемость.'),
'NsSpriteIdle.per_interact':('KEEP','Обновление спрайта при переключении уменьшения эффектов; engine callback.'),
'NsSpriteIdle.blink_frame':('KEEP','Детерминированный выбор кадра моргания; часть renderer, не сценарный диспетчер.'),
'NsSpriteIdle.wind_frame':('KEEP','Детерминированный выбор ветра/calm по времени и seed; сохранить текущую анимацию.'),
'NsSpriteIdle.render':('KEEP','Рендер кадра, дыхания и ветра; native show не заменяет внутреннюю композицию предоставленных материалов.'),
'ns_sprite_register':('KEEP','Регистрация поз и эмоций из данных; универсальный init helper вместо функции на каждого персонажа.'),
'nier_reset_speech_reveal':('KEEP','Сброс runtime-серии глитча реплики; нужна реакция на загрузку и новую строку.'),
'nier_reset_credit_reveal':('KEEP','Сброс runtime-серии появления титров; отдельный независимый канал времени эффекта.'),
'nier_speech_reveal_event':('KEEP','Связь Character callbacks с набором текста и глитчем; штатный протокол событий.'),
'nier_update_reveal':('KEEP','Общая формула эффекта появления, с fallback для renderer без shaders; уже устраняет дублирование.'),
'nier_speech_reveal_clock':('KEEP','Отслеживание начала реплики по runtime-серии и вызов общей формулы эффекта.'),
'nier_typed_reveal_clock':('KEEP','Адаптация сигнатуры ATL function к варианту typing; замена partial не упростит контракт.'),
'nier_credit_reveal_clock':('KEEP','Независимое время титров при общей формуле появления.'),
'NsAnimatedCg.__init__':('SIMPLIFY','Создание слоёв одного CG; добавить профиль качества и ограничить подготовку реально нужных слоёв.'),
'NsAnimatedCg.asset':('SIMPLIFY','Кэш Image внутри одного CG; сохранить ограниченный lifecycle вместо глобального кэша всех CG.'),
'NsAnimatedCg.tile':('KEEP','Преобразование записи экспортированных слоёв в изображение и позицию; чистый форматный helper.'),
'NsAnimatedCg.visit':('SIMPLIFY','Список предсказываемых ресурсов; ограничивать профилем качества и проверять память, не удалять engine method.'),
'NsAnimatedCg.render':('SIMPLIFY','Композиция дыхания, моргания и света; добавить High/Low/Static и единую границу масштабирования.'),
'NsAnimatedCg.render.draw':('KEEP','Локальная операция отрисовки слоя с alpha и смещением; не выносить в отдельную глобальную абстракцию.'),
'ns_cg_cutaway':('SIMPLIFY','Показ/скрытие CG над сценой; сохранить тег, художественный результат и единый профиль.'),
'ns_cg_gallery_image':('MERGE','Галерейная фабрика того же renderer; использовать общий путь получения видимого CG без постоянных новых экземпляров.'),
'_ns_audio_number':('KEEP','Проверка диапазона и конечности чисел; нужна для понятных ошибок публичного volume API.'),
'_ns_audio_options':('SIMPLIFY','Общая валидация громкости/затуханий/флагов; оставить компактной, не дублировать по входам.'),
'_ns_audio_resolve':('SIMPLIFY','Разрешение ключа/прямого пути и калибровки; единый каталог и loader Ren’Py, без второго поиска ресурсов.'),
'_ns_audio_state':('MERGE','Копирование зеркального аудиословаря; после миграции объединить с минимальным состоянием логических уровней.'),
'_ns_audio_apply_volume':('SIMPLIFY','Сведение сценического и комнатного множителей; room_sensitive относится к источнику, не ко всему int_.'),
'_ns_audio_play':('SIMPLIFY','Общий вызов renpy.music.play; убрать зеркала native-состояния и сохранить только нужную политику/параметры.'),
'ns_audio_volume':('SIMPLIFY','Плавный логический уровень канала; сохранять базовый коэффициент отдельно от акустики, не настройки микшера.'),
'ns_audio_stop':('NATIVE','Остановка должна опираться на native stop без собственного active. Оставить совместимый тонкий вход; простые сценарные stop сделать native.'),
'ns_audio_pause':('NATIVE','Пауза принадлежит native MusicContext; оставить совместимый вход, убрать дублирующий paused из своего словаря.'),
'ns_audio_restore':('SIMPLIFY','Восстановление уровня/миграция сохранения; native контекст авторитетен, устаревший active не должен воскрешать звук.'),
'ns_gallery_bg_title':('KEEP','Человекочитаемые названия фоновых ресурсов; полезное чистое преобразование данных для галереи.'),
'ns_gallery_play_track':('NATIVE','Только фиксированные аргументы play; перенести их в native Function/action после устранения конфликта состояния.'),
'ns_gallery_resume_menu':('NATIVE','Только play авторской темы с фиксированными fades; native action проще отдельной функции.'),
'ns_reset_day1':('MERGE','Сброс текущей истории; объединить таблицу исходных значений с фактическим RC4 start, сохранив значения.'),
'ns_d1_set_cast':('MERGE','Вторая схема расстановки; свести к одному batch/ручному механизму, сохранив совместимый вход legacy.'),
'ns_d1_shot':('REMOVE','Кандидат: активных ссылок не найдено. Удаление допустимо только после проверки генераторов, сериализованных ссылок и compatibility fixtures.'),
'ns_d1_expression':('REMOVE','Кандидат: активных ссылок не найдено; эмоции уже ставит общий stage. Удаление заблокировано до проверки совместимости.'),
'ns_d1_location':('REMOVE','Кандидат: активных ссылок не найдено; выполняет scene/show/set_cast с фиксированным dissolve. Сначала проверить legacy и генераторы.'),
'ns_d1_audio':('LEGACY','Вызывается старым ns_day1; не относится к текущему RC4, но ещё имеет активные текстовые зависимости.'),
'ns_day_silence':('SIMPLIFY','Остановка задействованных каналов перед заставкой; сохранить одну универсальную операцию и штатные stop.'),
'ns_day_title':('KEEP','Название дня с fallback; короткая общая таблица полезнее повторяющихся строк в сценарии.'),
'ns_day_glitch_clock':('KEEP','Временная формула глитча заставки дня; не заменять согласованный эффект.'),
'ns_name':('KEEP','Скрытое/известное имя по сохранённым знакомствам; самостоятельное правило истории.'),
'ns_reveal_name':('KEEP','Rollback-aware запись знакомства копированием списка; сохранить сюжетный контракт.'),
'ns_unknown_name_frame':('KEEP','Кадр редактированного имени и кратких символов; нужен художественный renderer.'),
'ns_unknown_name_displayable':('NATIVE','Обёртка без параметров над DynamicDisplayable; native выражение в screen проще.'),
'ns_revision_stage':('SIMPLIFY','Пакетная постановка и необязательная авторасстановка; убрать ограничение 3, уважать manual ATL/zorder и native scene list.'),
'ns_sprite_tag':('KEEP','Единый формат атрибутов спрайта/calm; используется интеграцией и превью.'),
'ns_sprite_story_tags':('KEEP','Сопоставление сюжетных эмоций каталогу анимации; это нужная адаптация реальных исходных материалов.'),
'ns_v33_reset':('MERGE','Общий reset используется текущим start и legacy; разделить актуальную таблицу состояния и совместимые старые входы.'),
'ns_v33_scene_music':('LEGACY','Музыкальная политика старых ns33-сцен; не удалять, пока их сохранения/метки поддерживаются.'),
'ns_v33_play_track':('LEGACY','Проигрыватель старых ns33-сцен со своим track marker; изолировать от текущего RC4.'),
'ns_v33_music_cue':('LEGACY','Старое сопоставление музыкальных указаний; имеются вызовы внутри legacy-истории.'),
'ns_v33_bg':('LEGACY','Старые ns33-фоны с автоматическим окружением; нельзя удалить по номеру версии.'),
'ns_v33_show':('SIMPLIFY','Текущий RC4 использует этот вход для спрайтов; имя v33 не делает его устаревшим. Сохранить совместимость, добавить ручные native параметры.'),
'ns_v33_hide':('SIMPLIFY','Текущий RC4 скрывает через него персонажей; совместить корректный CG-состав с native hide.'),
'ns_v33_show_cg':('LEGACY','Чёрная заглушка/эффекты старого ns33-CG; используется legacy, не подменять текущий анимированный путь.'),
'ns_v33_effect':('LEGACY','Эффекты старых ns33-сцен; native sound можно применять после изоляции legacy, не менять их уровень заранее.'),
'ns_v611_cg_transition':('NATIVE','Возвращает единственный Dissolve(.75); заменить явным стандартным объектом без дополнительной функции.'),
'ns_v611_bg':('SIMPLIFY','Актуальная смена локации; выбирать реальный native transition, сохранять keep_cast и синхронизировать акустику источников.'),
'ns_v611_reveal_opening':('KEEP','Отложенное первое открытие .76 секунды после меню; имеет конкретное назначение в согласованной постановке.'),
'ns_v611_amb':('SIMPLIFY','Составное окружение, библиотечная калибровка и акустика; универсальные параметры полезны, state mirrors не нужны.'),
'ns_v611_music':('SIMPLIFY','Подбор OST по сцене и однократное музыкальное намерение; отделить это от native состояния и сохранить музыкальные паузы.'),
'ns_v611_sfx':('NATIVE','Обычные эффекты мигрировать на native play sound с теми же калибровкой и fades; старый параметризованный вход временно сохранить.'),
'ns_v611_cg':('LEGACY','Сейчас нет активных вызовов, но ТЗ требует исправить контракт mode. Сохранить совместимый вход и общую логику переходов, не создавать второй renderer.'),
}

param={
'trans':'ATL Transform, который callback изменяет.', 'st':'Время показа текущего displayable/transform в секундах.',
'at':'Время анимации в секундах; не сохраняемый сюжетный таймер.', 'location':'Ключ/имя текущего фона.',
'active':'Флаг активности интерфейса мода.', 'event':'Событие Character callback.', 'kwargs':'Именованные аргументы движка или вызывающего компонента.',
'size':'Размер исходного холста (ширина, высота).', 'bottom':'Положение подошв в исходном холсте.',
'origin':'Смещение обрезанного материала в исходном холсте.', 'frames':'Матрица подготовленных кадров.', 'calm':'Безветренный вариант.',
'seed':'Стабильная фаза анимации.', 'properties':'Стандартные свойства Ren’Py Displayable.', 'clock':'Текущее время анимации.',
'width':'Доступная ширина рендера.', 'height':'Доступная высота рендера.', 'who':'Ключ персонажа/отображаемое имя по контексту.',
'pose':'Ключ позы из каталога.', 'area':'Размер объединяемого обрезанного изображения.', 'body':'Координаты слоя тела.',
'face':'Координаты слоя лица.', 'wind':'Координаты слоя ветра.', 'emotions':'Каталог эмоций и наличия кадров моргания.',
'started':'Runtime-отметка начала эффекта.', 'typing':'Признак продолжающегося набора текста.', 'typed':'Включение варианта эффекта для набора текста.',
'number':'Номер CG из ns_cg_layer_data; None у cutaway скрывает CG.', 'filename':'Имя файла в текущем каталоге/канале.',
'frame':'Запись слоя: файл, x, y, ширина, высота.', 'tile':'Разрешённый слой с его координатами.',
'opacity':'Прозрачность слоя.', 'dx':'Дополнительное смещение по X.', 'dy':'Дополнительное смещение по Y.',
'scale':'Масштаб превью.', 'value':'Проверяемое число или ожидаемое значение по контексту.', 'name':'Имя поля/экранной сущности для диагностики.',
'limit':'Необязательная верхняя граница.', 'volume':'Сценический множитель 0…1; для ns_audio_volume — логический уровень канала.',
'fadein':'Время нарастания в секундах.', 'fadeout':'Время затухания в секундах.', 'loop':'Повторять запись.', 'restart':'Принудительно начать заново.',
'cue':'Ключ каталога, прямой путь или STOP, если этот вход его поддерживает.', 'files':'Таблица ключ → файл.', 'gains':'Таблица калибровочных коэффициентов.',
'channel':'Имя существующего звукового канала.', 'state':'Копируемое состояние канала.', 'delay':'Время изменения громкости.',
'path':'Разрешённый путь к звуковому файлу.', 'gain':'Калибровочный коэффициент записи.', 'paused':'Приостановить или продолжить.',
'key':'Ключ ресурса/поля в соответствующем каталоге.', 'track':'Идентификатор трека OST.', 'people':'Состав персонажей; у reveal — variadic ключи знакомств.',
'transition':'Объект перехода или флаг перехода старого set_cast; смотреть сигнатуру и реализацию.',
'person':'Ключ персонажа; ns_v33 использует b2/n9/o6 и т.п., stage — twob/nines/sixo и т.п.',
'distance':'far, middle или close.', 'mood':'Эмоция/атрибут изображения.', 'background':'Ключ фона.', 'time':'Строка часов HUD.',
'music':'Ключ музыкального намерения либо None.', 'ambience':'Ключ/путь окружения по контракту legacy-входа.', 'interior':'Старый флаг выбора природы автобуса.',
'day':'Номер дня.', 'operations':'Список пакетных операций bg/show/hide/emotion.', 'emotion':'Эмоция из каталога анимации.',
'ident':'Идентификатор сцены в таблице метаданных.', 'bg':'Ключ старого фона.', 'position':'left/right/center у ns_v33_show.', 'cg':'Ключ CG или OFF.',
'mode':'Строка перехода текущего API; сейчас игнорируется — подтверждённый дефект.', 'keep_cast':'Сохранить персонажей при смене фона.',
'direction':'Старый музыкальный аргумент вида fadein 2 или fadeout 2.', 'crowd_volume':'Независимый множитель пионеров.',
'screen_name':'Имя проверяемого экрана.', 'widget':'ID проверяемого виджета.', 'displayable':'Проверяемый узел дерева отображения.',
'expected':'Ожидаемые поля scope экрана.', 'step':'Шаг автомата проверки.', 'args':'Позиционные аргументы движка/проверки.',
'items':'Варианты меню Ren’Py.', 'what':'Текст реплики.', 'short':'Краткое описание исключения.', 'full':'Полный traceback.',
'traceback_fn':'Функция получения traceback.', 'label':'Метка проверяемой истории.', 'picks':'План ответов на выборы.', 'a':'Позиционные аргументы исходного play.', 'k':'Именованные аргументы исходного play.', 'filenames':'Файл или список файлов native play.'}

examples={
'ns_v611_amb':'$ ns_v611_amb("ns_amb_bus", volume=.30, fadein=1.0)',
'ns_v611_music':'$ ns_v611_music("my_daily_life", volume=.50, loop=False)',
'ns_v611_sfx':'$ ns_v611_sfx("sfx_knock_door7_polite", volume=.25)',
'ns_audio_volume':'$ ns_audio_volume("ambience", .15, delay=2.0)',
'ns_audio_stop':'$ ns_audio_stop("ambience", fadeout=1.0)',
'ns_audio_pause':'$ ns_audio_pause("music", True)\n$ ns_audio_pause("music", False)',
'ns_v611_bg':'$ ns_v611_bg("ext_camp_entrance_day", "dissolve", keep_cast=False)',
'ns_v611_cg':'$ ns_v611_cg("cg_v6_dev_campfire_story", "dissolve")\n$ ns_v611_cg("OFF", "dissolve")',
'ns_cg_cutaway':'$ ns_cg_cutaway(6)\n$ ns_cg_cutaway()',
'ns_revision_stage':'$ ns_revision_stage([("show", "twob", "v33_idle_neutral", .5)], Dissolve(.55))',
'ns_v33_show':'$ ns_v33_show("b2", "idle_neutral", "center")',
'ns_v33_hide':'$ ns_v33_hide("b2")',
'ns_reveal_name':'$ ns_reveal_name("twob", "nines")',
'ns_name':'$ display_name = ns_name("twob")',
'ns_sprite_tag':'$ image_tag = ns_sprite_tag("2b", "idle", "neutral", calm=True)',
'ns_reset_day1':'$ ns_reset_day1()  # только начало новой истории; сбрасывает её флаги',
'ns_day_silence':'$ ns_day_silence()  # перед заставкой',
'ns_day_title':'$ title = ns_day_title(1)',
'ns_d1_shot':'$ ns_d1_shot("twob", "middle", "neutral")  # персонаж уже в ns_d1_cast',
'ns_d1_expression':'$ ns_d1_expression("twob", "neutral")  # персонаж уже в кадре',
'ns_d1_location':'$ ns_d1_location("bus", [], time="10:30")',
'ns_unknown_name_displayable':'add ns_unknown_name_displayable()  # внутри name box screen',
'NsSpriteIdle.visit':'# Метод вызывает Ren’Py у зарегистрированного NsSpriteIdle при обходе displayable.',
'NsSpriteIdle.per_interact':'# Метод вызывает Ren’Py при новом взаимодействии; пример входа: show ns_2b idle neutral.',
'NsSpriteIdle.render':'show ns_2b idle neutral  # render вызывает движок, не автор сценария',
'NsAnimatedCg.visit':'add NsAnimatedCg(6)  # движок вызывает visit для предсказания ресурсов',
'NsAnimatedCg.render':'add NsAnimatedCg(6)  # внутри screen; render вызывает движок',
'NsAnimatedCg.__init__':'add NsAnimatedCg(6)  # внутри screen',
}

functions=[]
for i,f in enumerate(data['functions'],1):
    name=f['qualname'];simple=f['name'];f['id']='F%03d'%i
    if f['file'].startswith('tests/'):
        category='SIMPLIFY'
        purpose='Проверка '+simple+': сохранить сценарий проверки, вынести в тематический тест и заменить обязательные assert на if/raise; не запускать в обычной игре.'
    else:
        if name not in meta:raise RuntimeError('Unclassified '+name)
        category,purpose=meta[name]
    f['category']=category;f['purpose']=purpose
    body=f['body'];indent=len(body.splitlines()[0])-len(body.splitlines()[0].lstrip())
    tree=ast.parse('\n'.join(l[indent:] if l.startswith(' '*indent) else '' for l in body.splitlines()))
    node=tree.body[0]
    args=node.args
    arguments=[a.arg for a in args.args if a.arg!='self']+[a.arg for a in args.kwonlyargs]
    if args.vararg:arguments.append(args.vararg.arg)
    if args.kwarg:arguments.append(args.kwarg.arg)
    f['parameters']={a:param.get(a,'Аргумент проверяемого компонента; конкретное значение показано в примере вызывающего кода.') for a in arguments}
    writes={n.id for n in ast.walk(tree) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store)}
    loads={n.id for n in ast.walk(tree) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load)}
    globals_=loads-writes-set(arguments)-{'self',simple}-set(dir(builtins))
    f['globals']=sorted(x for x in globals_ if x.startswith(('ns','nier','Nier','Ns')) or x in ('config','store','persistent','_preferences'))
    if f['file'].startswith('tests/'):
        save='Только opt-in QA; может подменять функции движка, запускать метки, писать отчёты/сохранения. Восстановление hooks и изоляция теста обязательны.'
    elif 'reveal' in f['file']:
        save='Счётчики NierRevealTiming runtime-only, намеренно не являются сюжетным состоянием; after-load сбрасывает эффект. Native набором/skip владеет Ren’Py.'
    elif 'audio' in f['file'] or simple in ('ns_v611_amb','ns_v611_music','ns_v611_sfx','ns_day_silence','ns_d1_audio','ns_v33_play_track','ns_v33_music_cue','ns_v33_scene_music','ns_v33_effect'):
        save='Сейчас одновременно затрагиваются native MusicContext и/или сохранённые маркеры API. Настройки preferences — отдельный уровень; NierAudioScope runtime-only. Конкретные writes и вызовы приведены ниже; требуется проверка save/load/rollback и native-сосуществования.'
    elif name.startswith(('NsAnimatedCg.','NsSpriteIdle.')):
        save='Displayable принадлежит native scene list; кадр вычисляется из st/at и данных экземпляра. Render-кэш и redraw не являются сюжетными флагами. Проверять сериализацию показа, hide и предсказание ресурсов.'
    elif f['store_writes'] or f['setattr']:
        save='Изменяет store/default-состояние; оно участвует в сохранениях и rollback. После объединения/переноса нужны fixtures старого состояния и проверка обратного хода.'
    else:
        save='Прямых присваиваний store не обнаружено. Побочные эффекты через engine вызовы, изменяемые объекты и дочерние функции анализируются отдельно; отсутствие прямого write не означает чистоту.'
    f['save_rollback']=save
    example=examples.get(name,examples.get(simple))
    if example is None:
        actual=[r['text'] for r in f['references'] if re.search(r'\b'+re.escape(simple)+r'\s*\(',r['text']) and not r['text'].startswith(('def ','class ','#','super('))]
        if actual:example=actual[0]
        elif f['references']:example=f['references'][0]['text']
        else:example='# Вызывается протоколом/вложенным кодом; самостоятельного сценарного входа нет.'
    f['example']=example
    functions.append(f)

counts=collections.Counter(f['category'] for f in functions)
lines=['# Каталог функций RC4 перед рефакторингом','',
 'Дата: 30 ноября 2026 года. Все 103 определения из 72 активных RPY; 77 рабочих и 26 тестовых. Категории — предложение для согласования, не запись об уже выполненном удалении.',
 '', 'Названия версий не определяют категорию. Методы `visit/render/per_interact` вызываются движком даже при нуле текстовых ссылок. Статические ссылки включают косвенные callbacks; это консервативный граф, а не доказательство отсутствия вызова из сохранения или генератора.',
 '', '| Категория | Определений |','| --- | --- |']
lines += ['| '+key+' | '+str(counts[key])+' |' for key in ('KEEP','SIMPLIFY','NATIVE','MERGE','LEGACY','REMOVE')]
lines += ['', 'Каждая сигнатура ниже содержит текущие значения по умолчанию. Примеры взяты из актуального вызывающего кода либо показывают публичный вход. Для внутренних callback аргументы предоставляет движок; примеры регистрации не надо повторно выполнять в проекте.', '']
for f in functions:
    lines += ['## '+f['id']+' — '+f['qualname']+' — '+f['category'], '',
       'Источник: `'+f['file']+':'+str(f['line'])+'`.', '', '```python',f['signature'],'```','',
       '**Назначение и необходимость:** '+f['purpose'],'',
       '**Параметры:** '+('; '.join('`'+k+'` — '+v for k,v in f['parameters'].items()) or 'Нет пользовательских параметров.'),'',
       '**Зависимости:** '+(', '.join('`'+x+'`' for x in sorted(set(f['calls']+f['globals']))) or 'Прямых пользовательских зависимостей не найдено.'),'',
       '**Побочные эффекты:** store writes: '+(', '.join(f['store_writes']) or 'не обнаружены')+
       '; setattr: '+str(f['setattr'])+'; engine calls: '+(', '.join(f['engine_calls']) or 'не обнаружены')+'.','',
       '**Сохранения/rollback:** '+f['save_rollback'],'',
       '**Вызывающие компоненты:** '+('; '.join('`'+r['file']+':'+str(r['line'])+'`' for r in f['references'][:5]) or 'Нет явных текстовых ссылок.')+
       ('; '+', '.join(f['implicit_callers']) if f['implicit_callers'] else '')+
       ('; всего '+str(len(f['references']))+' текстовых ссылок, полный список в function_inventory.json.' if len(f['references'])>5 else ''),'',
       '**Native-вариант/действие:** '+f['category']+'. '+('Для REMOVE сначала проверить старые сохранения и генераторы; сейчас не удалено.' if f['category']=='REMOVE' else f['purpose']), '',
       'Пример использования в существующем контексте:', '', '```renpy',f['example'],'```','']
(DOCS/'FUNCTION_AUDIT.md').write_text('\n'.join(lines),encoding='utf-8')

public={'ns_v611_amb','ns_v611_music','ns_v611_sfx','ns_audio_volume','ns_audio_stop','ns_audio_pause',
        'ns_v611_bg','ns_v611_cg','ns_cg_cutaway','ns_revision_stage','ns_v33_show','ns_v33_hide',
        'ns_reveal_name','ns_name','ns_reset_day1','ns_day_silence','ns_day_title','ns_sprite_tag'}
api=['# Справочник API: текущая RC4.2','',
     'Статус: справочник фактически установленных сигнатур до согласования рефакторинга. Проектируемая схема находится в REFACTOR_REPORT.md. Наличие примера не означает, что известные дефекты mode, int_-акустики или состава 4+ уже исправлены.', '',
     'Каталог ресурсов остаётся в существующих assets/OST модулях. Идентификаторы `b2/n9` у ns_v33_show отличаются от `twob/nines` у batch stage. Не угадывать новый идентификатор по имени персонажа.', '',
     '## Сценарные входы', '']
for f in functions:
    if f['name'] not in public or f['qualname']!=f['name']:continue
    api += ['### '+f['name'],'','```python',f['signature'],'```','',f['purpose'],'',
       '; '.join('`'+k+'` — '+v for k,v in f['parameters'].items()),'',
       '```renpy',f['example'],'```','',
       '[Зависимости и побочные эффекты '+f['id']+'](FUNCTION_AUDIT.md#'+f['id'].lower()+'--'+f['qualname'].lower().replace('_','_')+'--'+f['category'].lower()+').','']
api += ['## Внутренние и совместимые входы','',
        'Остальные 85 определений перечислены в FUNCTION_AUDIT.md с полной сигнатурой, параметрами и примером существующего контекста. Это методы renderer, lifecycle callbacks, legacy-входы и тесты. Вызывать их в сценарии вместо входов выше без конкретной причины не следует. Правило выбора:', '',
        '- Обычный показ/скрытие — native `scene/show/hide/with` там, где не нужна пакетная расстановка.',
        '- Простые эффекты и очереди — штатные `play/stop/queue` после устранения конфликта сохраняемого API; до реализации действует текущий AUDIO_API.md.',
        '- Акустика состава и музыкальное намерение имеют реальную политику и могут оставаться адаптерами.',
        '- `render/visit/per_interact`, ATL clocks и Character callbacks вызывает Ren’Py. Повторно регистрировать callbacks из документации нельзя.', '',
        '## После согласования', '',
        'При реализации справочник обновляется вместе с кодом: стандартные объекты переходов/None, ручные Transform/ATL/zorder, качество CG и источник акустики. Несуществующие новые функции в этом справочнике не объявляются реализованными.', '',
        'Подробности звука и действующие ограничения — AUDIO_API.md. Ошибки и этапы миграции — REFACTOR_REPORT.md.']
(DOCS/'API_REFERENCE.md').write_text('\n'.join(api),encoding='utf-8')
for f in functions:f.pop('body',None)
(OUT/'function_inventory.json').write_text(json.dumps(dict(categories=dict(counts),functions=functions),ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'active_rpy_manifest.json').write_text(json.dumps(data['files'],ensure_ascii=False,indent=2),encoding='utf-8')
print('categories',dict(counts),'public API',len(public),'total',len(functions))
