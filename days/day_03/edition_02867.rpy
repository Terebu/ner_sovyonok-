# -*- coding: utf-8 -*-
label ns_ed_3_02867:
    pass
    $ save_name = "Слияние веток"
    $ ns_d1_scene_name = "Слияние веток"
    $ ns_v611_scene = "Слияние веток"
    # Музыкальный акцент: Возврат из дневных ветвей и подготовка общего вечера.
    stop music fadeout 2.0
    hide ns_ed_frame
    hide ns_d1_twob
    hide ns_d1_nines
    hide ns_d1_sixo
    hide ns_d1_twentyone
    hide ns_d1_white
    hide ns_d1_a2
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.45), always=True)
    # DOCX служебная ремарка, абзац 13170: Пауза
    # DOCX 3.0: абзац 13171
    "Решающая партия вышла самой упорной и длинной."
    # DOCX 3.0: абзац 13172
    "К этому моменту даже я уже вслух пересчитывал очки после каждого розыгрыша, хотя полчаса назад не собирался воспринимать матч всерьёз."
    # DOCX 3.0: абзац 13173
    "6O едва успевала выкрикивать счёт и ставить чёрточки в блокноте."
    # DOCX 3.0: абзац 13174
    "Над площадкой висело лёгкое облачко пыли, поднимавшееся при каждом резком рывке."
    # DOCX 3.0: абзац 13175
    "В середине сета после неточного паса мяч улетел далеко к боковой линии на половине Пополы."
    # DOCX 3.0: абзац 13176
    "Она рванула за ним изо всех сил."
    # DOCX 3.0: абзац 13177
    "В последнем шаге она успела подставить руки и подбить мяч обратно в центр, но при резком торможении кед поехал по сухому песку."
    # DOCX служебная ремарка, абзац 13178: Звук: шуршание песка, глухой стук падения
    # DOCX 3.0: абзац 13179
    "Попола потеряла опору и упала на колено, прочертив по земле короткую полосу."
    # DOCX 3.0: абзац 13180
    "Её напарник попытался перекинуть спасённый мяч через сетку, но не дотянулся, и мяч упал рядом."
    # DOCX 3.0: абзац 13181
    "6O уже набрала воздух, чтобы объявить очко, но тут же осеклась."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13182
    ns_sixo "Стоп, подождите!"
    # DOCX 3.0: абзац 13182
    ns_sixo "Попола, ты цела?!"
    # DOCX 3.0: абзац 13183
    "Попола упёрлась ладонью в землю и быстро встала."
    # DOCX 3.0: абзац 13184
    "Опустила взгляд на колено: кожа была содрана, к свежей ссадине прилипли мелкие песчинки."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13185
    ns_popola "Да ерунда."
    # DOCX 3.0: абзац 13185
    ns_popola "Сейчас."
    # DOCX 3.0: абзац 13186
    "Игра замерла, и я сразу подошёл ближе."
    # DOCX 3.0: абзац 13187
    ns_semyon "Сильно ободрала?"
    # DOCX 3.0: абзац 13188
    "Она осторожно согнула и разогнула ногу, проверяя сустав."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13189
    ns_popola "Нет, просто царапина."
    # DOCX 3.0: абзац 13190
    "6O бросила блокнот на скамейку."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13191
    ns_sixo "У меня вода с собой!"
    # DOCX 3.0: абзац 13192
    "Она вытащила из сумки небольшую бутылку и протянула Пополе."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13193
    ns_popola "Спасибо."
    # DOCX 3.0: абзац 13194
    "Попола отошла к краю площадки, наклонилась и аккуратно смыла с колена песок."
    # DOCX 3.0: абзац 13195
    "Потом вернула бутылку 6O и ещё раз глянула на ссадину."
    # DOCX 3.0: абзац 13196
    ns_semyon "Может, хватит на сегодня?"
    # DOCX 3.0: абзац 13197
    "Попола обвела взглядом ребят, терпеливо ждавших на площадке."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13198
    ns_popola "Да нет, нога вообще не болит."
    # DOCX 3.0: абзац 13198
    ns_popola "Доиграем партию, потом заскочу в медпункт."
    # DOCX 3.0: абзац 13199
    "Она сделала пару пробных шагов, убедилась, что наступать легко, и вернулась на позицию."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13200
    ns_popola "Продолжаем."
    # DOCX 3.0: абзац 13201
    "6O подхватила блокнот."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13202
    ns_sixo "Ладно!"
    # DOCX 3.0: абзац 13202
    ns_sixo "Но если начнёт тянуть или болеть — сразу останавливаем!"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13203
    ns_popola "Обещаю."
    # DOCX 3.0: абзац 13204
    "Все разошлись по местам, и матч продолжился."
    # DOCX 3.0: абзац 13205
    "Первые пару розыгрышей я ещё поглядывал на неё с опаской, но Попола двигалась легко и быстро, уже, похоже, забыв про ссадину."
    # DOCX 3.0: абзац 13206
    "Победное очко её команде принесла подача партнёра: мяч перелетел через сетку, принимающие сбили траекторию, и вторым касанием мяч ушёл в аут."
    # DOCX 3.0: абзац 13207
    "6O высоко подняла руку."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13208
    ns_sixo "Всё!"
    # DOCX 3.0: абзац 13208
    ns_sixo "Пятнадцать — двенадцать!"
    # DOCX 3.0: абзац 13208
    ns_sixo "Победила команда Пополы!"
    # DOCX 3.0: абзац 13209
    "Она заглянула в свои записи."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13210
    ns_sixo "Две партии из трёх!"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13211
    "Победители радостно зашумели, а Попола с улыбкой дала «пять» стоявшей рядом девочке."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
label ns_ed_3_02908:
    pass
    if not (ns_edition_flags.get('day3_popola_team', -1) == 0):
        jump ns_ed_3_02918
    # DOCX служебная ремарка, абзац 13212: IF Семён играл в команде Пополы
    # DOCX 3.0: абзац 13213
    "Я подошёл и протянул ей ладонь."
    # DOCX 3.0: абзац 13214
    ns_semyon "Ну что, с победой нас!"
    # DOCX 3.0: абзац 13215
    "Попола звонко хлопнула по моей ладони."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13216
    ns_popola "Отлично сыграли!"
    # DOCX 3.0: абзац 13217
    ns_semyon "Особенно с учётом стартового уровня одного конкретного участника."
    # DOCX 3.0: абзац 13218
    "Она рассмеялась."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13219
    ns_popola "Зато к концу ты вполне уверенно держал заднюю линию."
    # DOCX 3.0: абзац 13220
    ns_semyon "Значит, в следующий раз уже не так стыдно будет проситься в состав."
    # DOCX 3.0: абзац 13221
    ns_popola "Всегда рады!"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13222
    "Я посмотрел на сетку."
    # DOCX 3.0: абзац 13223
    "Перед первой партией я надеялся хотя бы не слишком мешать своим, а в итоге получилось вполне достойно."
    jump ns_ed_3_02932
label ns_ed_3_02918:
    pass
    if not (ns_edition_flags.get('day3_popola_team', -1) == 1):
        jump ns_ed_3_02932
    # DOCX служебная ремарка, абзац 13224: END
    # DOCX служебная ремарка, абзац 13225: IF Семён играл против команды Пополы
    # DOCX 3.0: абзац 13226
    "Я обошёл стойку сетки и подошёл к ней."
    # DOCX 3.0: абзац 13227
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 13227
    ns_semyon "Признаю поражение."
    show ns_ed_cg ed3_d3cg_09_popola_after_match as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 13228
    "Попола обернулась с победной улыбкой."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13229
    ns_popola "Спасибо за отличную игру!"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 13230
    ns_semyon "Прошу только зафиксировать в протоколе: одну партию мы у вас всё-таки вырвали."
    # DOCX 3.0: абзац 13231
    "Она улыбнулась."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13232
    ns_popola "Я помню."
    # DOCX 3.0: абзац 13233
    "Стоявшая рядом 6O торжественно подняла свой блокнот."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13234
    ns_sixo "Я тоже помню!"
    # DOCX 3.0: абзац 13234
    ns_sixo "Всё занесено в историю!"
    # DOCX 3.0: абзац 13235
    ns_semyon "Прекрасно."
    # DOCX 3.0: абзац 13235
    ns_semyon "Историческая справедливость восторжествовала."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13236
    "Попола рассмеялась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13237
    ns_popola "В следующий раз дадим шанс на реванш."
    # DOCX 3.0: абзац 13238
    ns_semyon "Ловлю на слове."
    # DOCX 3.0: абзац 13239
    "Вот ведь штука: шёл посидеть в тени на лавочке, а ухожу с назначенным реваншем."
label ns_ed_3_02932:
    pass
    # DOCX служебная ремарка, абзац 13240: END
    # DOCX 3.0: абзац 13241
    "Один из ребят подобрал укатившийся к ограде мяч."
    # DOCX 3.0: абзац 13242
    ns_pioneer "Может, ещё одну?"
    # DOCX 3.0: абзац 13243
    "Попола сверилась с часами и покосилась на колено."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13244
    ns_popola "Я пас на сегодня — надо умыться и привести себя в порядок."
    # DOCX 3.0: абзац 13245
    "Она улыбнулась остальным."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13246
    ns_popola "А вы играйте без меня."
    # DOCX 3.0: абзац 13247
    "Парень подкинул мяч."
    # DOCX 3.0: абзац 13248
    ns_pioneer "Ладно, тогда сейчас перетасуем команды."
    # DOCX 3.0: абзац 13249
    "Попола подошла к скамейке, взяла сумку и полотенце."
    # DOCX 3.0: абзац 13250
    "6O тем временем отдала свой блокнот пионерке, вызвавшейся судить следующий сет."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13251
    ns_sixo "Только потом обязательно верни!"
    # DOCX 3.0: абзац 13252
    "Пионерка" "Не потеряю!"
    # DOCX 3.0: абзац 13253
    "Я подошёл к Пополе."
    # DOCX 3.0: абзац 13254
    ns_semyon "Ты сейчас в медпункт?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13255
    ns_popola "Ага."
    # DOCX 3.0: абзац 13255
    ns_popola "Заклею пластырем, чтобы шорты или юбка потом не цепляли."
    # DOCX 3.0: абзац 13256
    ns_semyon "Проводить тебя?"
    # DOCX 3.0: абзац 13256
    ns_semyon "Всё равно до ужина свободен."
    # DOCX 3.0: абзац 13257
    ns_popola "Пойдём, буду рада."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13258
    "Мы махнули остальным и вышли за калитку."
    # DOCX 3.0: абзац 13259
    "За спиной почти сразу снова застучал мяч — новая партия пошла уже без нас."
    # DOCX служебная ремарка, абзац 13260: Пауза
    # DOCX служебная ремарка, абзац 13261: Локация: аллея -> крыльцо медпункта — ext_path_day -> ext_aidpost_day
    # DOCX 3.0: абзац 13262
    "Под деревьями на аллее было несравнимо прохладнее, чем на открытом песке."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 13263
    "Я расстегнул верхнюю пуговицу рубашки и слегка ослабил узел галстука."
    # DOCX 3.0: абзац 13264
    "Попола пару раз бросила взгляд на колено, но шла бодро, обычным шагом, даже не прихрамывая."
    # DOCX 3.0: абзац 13265
    ns_semyon "Не жалеешь, что рванула за тем мячом?"
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13266
    ns_popola "Ни капли."
    # DOCX 3.0: абзац 13266
    ns_popola "Надо было просто тормозить поаккуратнее."
    # DOCX 3.0: абзац 13267
    ns_semyon "Зато ведь почти вытащила."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13268
    ns_popola "Вот именно!"
    # DOCX 3.0: абзац 13268
    ns_popola "Ещё бы пас после этого прошёл — было бы совсем красиво."
    # DOCX 3.0: абзац 13269
    "Она усмехнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13270
    ns_semyon "Тебе и правда здорово заходит волейбол."
    # DOCX 3.0: абзац 13271
    ns_popola "Очень."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13271
    ns_popola "Сегодня прямо уходить не хотелось."
    # DOCX 3.0: абзац 13272
    "Она перекинула полотенце на другое плечо."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13273
    ns_popola "Но если останусь ещё на сет, потом затянет на следующий."
    # DOCX 3.0: абзац 13273
    ns_popola "А вечером я хочу успеть на выступление Деволы."
    # DOCX 3.0: абзац 13274
    ns_semyon "Она сегодня поёт одна?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13275
    ns_popola "Собиралась попробовать."
    # DOCX 3.0: абзац 13275
    ns_popola "Мы потом ещё вместе дойдём до эстрады."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX служебная ремарка, абзац 13276: Спрайт: Попола — тёплая улыбка
    # DOCX 3.0: абзац 13277
    ns_popola "Мне самой ужасно интересно, как у неё получится."
    # DOCX 3.0: абзац 13278
    ns_semyon "Выходит, тебя сегодня на сцене не будет?"
    # DOCX 3.0: абзац 13279
    ns_popola "Сегодня я в зале, в роли группы поддержки."
    # DOCX 3.0: абзац 13280
    ns_semyon "Заслуженный отдых после трёх партий."
    # DOCX 3.0: абзац 13281
    "Она рассмеялась."
    hide ns_ed_frame
    $ ns_background('ext_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 13282
    "Дойдя до медпункта, Попола поднялась на крыльцо и толкнула дверь."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13283
    ns_popola "Подождёшь минутку?"
    # DOCX 3.0: абзац 13283
    ns_popola "Я мигом."
    # DOCX 3.0: абзац 13284
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 13285
    "Она скрылась внутри с вещами, а я остался стоять на крыльце, облокотившись о деревянные перила."
    # DOCX 3.0: абзац 13286
    "Только сейчас, когда не надо было носиться по песку, тело наконец предъявило счёт: предплечья приятно гудели, ноги налились усталостью."
    # DOCX 3.0: абзац 13287
    "Но настроение при этом держалось отличное."
    # DOCX 3.0: абзац 13288
    "Кто бы сказал утром, что три партии в волейбол так здорово разгрузят голову."
    # DOCX 3.0: абзац 13289
    "Через несколько минут дверь снова распахнулась."
    # DOCX 3.0: абзац 13290
    "Попола вышла уже налегке, без сумки и полотенца."
    # DOCX 3.0: абзац 13291
    "На колене белел аккуратный кусок пластыря."
    # DOCX 3.0: абзац 13292
    ns_semyon "Ну вот."
    # DOCX 3.0: абзац 13292
    ns_semyon "Уже и боевые награды подоспели."
    # DOCX 3.0: абзац 13293
    "Она глянула на пластырь и рассмеялась."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13294
    ns_popola "Да ерунда какая."
    # DOCX 3.0: абзац 13294
    ns_popola "Промыла и заклеила — к завтрашнему утру уже забуду."
    # DOCX 3.0: абзац 13295
    "Она спустилась со ступенек."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13296
    ns_popola "Пойду теперь умоюсь и переоденусь перед ужином."
    # DOCX 3.0: абзац 13296
    ns_popola "Сумку с полотенцем оставила внутри, заберу позже."
    # DOCX 3.0: абзац 13297
    "Я глянул на часы — до ужина оставалось не так уж много."
    # DOCX 3.0: абзац 13298
    "Мы дошли вместе до ближайшей развилки."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13299
    ns_popola "Кстати, спасибо, что заглянул сегодня на площадку."
    # DOCX 3.0: абзац 13300
    ns_semyon "Да мне и самому понравилось."
    # DOCX 3.0: абзац 13300
    ns_semyon "Хотя ещё в обед я клялся, что сегодня никакого спорта."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13301
    ns_popola "Значит, приходи ещё."
label ns_ed_3_02988:
    pass
    if not (ns_edition_flags.get('day3_popola_team', -1) == 0):
        jump ns_ed_3_02992
    # DOCX служебная ремарка, абзац 13302: IF Семён играл в команде Пополы
    # DOCX 3.0: абзац 13303
    ns_semyon "Приду."
    # DOCX 3.0: абзац 13303
    ns_semyon "Только пообещай никому не рассказывать про мою разведывательную подачу."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13304
    "Попола расхохоталась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13305
    ns_popola "Поздно — её видела вся площадка."
    # DOCX 3.0: абзац 13306
    ns_semyon "Надеюсь, 6O хотя бы не внесла её в блокнот отдельной строкой."
    # DOCX 3.0: абзац 13307
    ns_popola "Вот этого гарантировать не могу."
    jump ns_ed_3_02998
label ns_ed_3_02992:
    pass
    if not (ns_edition_flags.get('day3_popola_team', -1) == 1):
        jump ns_ed_3_02998
    # DOCX служебная ремарка, абзац 13308: END
    # DOCX служебная ремарка, абзац 13309: IF Семён играл против команды Пополы
    # DOCX 3.0: абзац 13310
    ns_semyon "Приду."
    # DOCX 3.0: абзац 13310
    ns_semyon "Только чур к тому времени забыть итоговый счёт сегодняшних партий."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13311
    "Попола хитро улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13312
    ns_popola "Не выйдет."
    # DOCX 3.0: абзац 13312
    ns_popola "Две из трёх!"
    # DOCX 3.0: абзац 13313
    ns_semyon "Вот же злопамятный человек."
    # DOCX 3.0: абзац 13314
    "Она рассмеялась."
label ns_ed_3_02998:
    pass
    # DOCX служебная ремарка, абзац 13315: END
    # DOCX 3.0: абзац 13316
    "У развилки Попола остановилась и кивнула в сторону жилых домиков."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13317
    ns_popola "Мне сюда."
    # DOCX 3.0: абзац 13317
    ns_popola "Увидимся вечером!"
    # DOCX 3.0: абзац 13318
    ns_semyon "До встречи!"
    # DOCX служебная ремарка, абзац 13319: Спрайт: Попола машет рукой и уходит
    # DOCX 3.0: абзац 13320
    "Она помахала мне и пошла к своему домику."
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 13321
    "Я проводил её взглядом и свернул обратно на главную аллею."
    # DOCX 3.0: абзац 13322
    "После такого матча хотелось одного: спокойно поужинать и провести остаток вечера исключительно сидя."
    # DOCX 3.0: абзац 13323
    "Благо скамеек на эстраде хватало с избытком."
    # DOCX 3.0: абзац 13324
    "И самое приятное — двигать их сегодня больше никто не заставит."
    jump ns_ed_3_03008
    jump ns_ed_3_03007
