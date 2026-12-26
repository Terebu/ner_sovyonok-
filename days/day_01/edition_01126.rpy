# -*- coding: utf-8 -*-
label ns_ed_1_01126:
    pass
    $ save_name = "Сцена 3. Планы на утро"
    $ ns_d1_scene_name = "Сцена 3. Планы на утро"
    $ ns_v611_scene = "Сцена 3. Планы на утро"
    # Музыкальный акцент: Лёгкое обсуждение утренних планов.
    play music "mods/Nier sovyonok/audio/ost/frolic.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["frolic"])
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
    # Ремарка сценария: Объединение веток.
    # DOCX служебная ремарка, абзац 1797: Спрайт: Попола смотрит на наручные часы
    # DOCX 3.0: абзац 1798
    "Я допивал чай, когда Попола глянула на часы."
    # DOCX 3.0: абзац 1799
    "Она поставила стакан и повернулась к сестре."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1800
    ns_popola "Девола, нам пора."
    # DOCX 3.0: абзац 1800
    ns_popola "Хочется закончить со шкафами до того, как кто-нибудь придёт."
    # DOCX 3.0: абзац 1801
    "Девола отодвинула стул и взяла поднос."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1802
    ns_devola "Ладно, пошли."
    # DOCX 3.0: абзац 1803
    "Попола собрала посуду и кивнула нам."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1804
    ns_popola "Всем хорошего дня."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 1805
    ns_sixo "И вам!"
    # DOCX 3.0: абзац 1806
    "Девола глянула на меня."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1807
    ns_devola "Осваивайся, новенький."
    # DOCX 3.0: абзац 1808
    ns_semyon "Постараюсь."
    # DOCX служебная ремарка, абзац 1809: Спрайт: Девола и Попола берут подносы, относят посуду и уходят из столовой
    # DOCX 3.0: абзац 1810
    "Обе сестры подняли подносы и пошли к окну приёма посуды."
    hide ns_d1_popola
    hide ns_d1_devola
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1811
    "Я проводил их взглядом."
    # DOCX 3.0: абзац 1812
    "Они поставили подносы и вместе вышли за дверь — даже шаг у них был почти одинаковый."
    # DOCX 3.0: абзац 1813
    "Я повернулся к 9S и 6O."
    # DOCX 3.0: абзац 1814
    ns_semyon "Они всегда вместе?"
    # DOCX 3.0: абзац 1815
    "6O посмотрела на закрывшуюся за сёстрами дверь."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 1816
    ns_sixo "Почти всегда."
    # DOCX 3.0: абзац 1816
    ns_sixo "Очень редко увидишь одну без другой."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1817
    ns_nines "Ну, они же сёстры."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 1818
    ns_sixo "Да не все сёстры настолько дружные!"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1819
    ns_nines "Тоже верно."
    # DOCX 3.0: абзац 1820
    "Я допил ещё глоток чая."
    # DOCX 3.0: абзац 1821
    "Когда сёстры ушли, за столом стало просторнее."
    # DOCX 3.0: абзац 1822
    "Шум в столовой при этом никуда не делся: звенела посуда, у раздачи снова выстроилась небольшая очередь, кто-то смеялся у окна."
    # DOCX 3.0: абзац 1823
    "6O доела завтрак и начала складывать посуду на поднос."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 1824
    ns_sixo "Я, наверное, вернусь к цветам."
    # DOCX 3.0: абзац 1824
    ns_sixo "Пока солнце не так сильно печёт, надо ещё немного поработать."
    # DOCX 3.0: абзац 1825
    ns_semyon "Решила не оставлять своих подопечных надолго?"
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 1826: Спрайт: 6O — улыбается
    # DOCX 3.0: абзац 1827
    "6O улыбнулась."
    # DOCX 3.0: абзац 1828
    ns_sixo "Ну, им же нужно внимание."
    # DOCX 3.0: абзац 1828
    ns_sixo "Особенно пока бутоны ещё не раскрылись."
    # DOCX 3.0: абзац 1829
    "Она глянула на меня."
    # DOCX 3.0: абзац 1830
    ns_sixo "А то придёшь потом, а там уже всё отцвело!"
    # DOCX 3.0: абзац 1831
    ns_semyon "Уважительная причина."
    # DOCX 3.0: абзац 1832
    ns_sixo "Вот именно!"
    # DOCX 3.0: абзац 1833
    "Она аккуратно составила стакан и тарелку на поднос."
    # DOCX 3.0: абзац 1834
    "9S тем временем отодвинул свою пустую тарелку."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1835
    ns_nines "А мне надо забежать в домик за приёмником."
    # DOCX 3.0: абзац 1835
    ns_nines "И потом в клуб."
    # DOCX 3.0: абзац 1836
    ns_semyon "Всё-таки хочешь его добить?"
    # DOCX 3.0: абзац 1837
    ns_nines "Конечно."
    # DOCX 3.0: абзац 1837
    ns_nines "Там наверняка контакт надо перепаять."
    # DOCX 3.0: абзац 1837
    ns_nines "В клубе и паяльник, и свет нормальный."
    # DOCX 3.0: абзац 1838
    ns_semyon "Удачи с ним."
    # DOCX 3.0: абзац 1839
    ns_nines "Спасибо!"
    # DOCX 3.0: абзац 1840
    "Он повернулся ко мне."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1841
    ns_nines "Семён, а ты что делать собираешься?"
    # DOCX 3.0: абзац 1842
    "Я глянул в окно столовой."
    # DOCX 3.0: абзац 1843
    "За стеклом тянулась знакомая дорожка к жилым домикам."
    # DOCX 3.0: абзац 1844
    "В прошлых сменах к этому часу Ольга Дмитриевна уже наверняка повесила бы на меня пару поручений."
    # DOCX 3.0: абзац 1845
    "Обычно всё начиналось с невинного «Семён, ты сейчас не занят?», а заканчивалось списком дел до самого обеда."
    # DOCX 3.0: абзац 1846
    "То отнести ящики, то помочь в библиотеке, то подмести площадку."
    # DOCX 3.0: абзац 1847
    "А сегодня?"
    # DOCX 3.0: абзац 1848
    "Никто не требует обходной лист."
    # DOCX 3.0: абзац 1849
    "Никто не ловит меня у выхода с метлой в руках."
    # DOCX 3.0: абзац 1850
    "Никто не спрашивает, почему я до сих пор не записался на дежурство."
    # DOCX 3.0: абзац 1851
    "Свободное утро."
    # DOCX 3.0: абзац 1852
    "Даже непривычно."
    # DOCX 3.0: абзац 1853
    ns_semyon "Пока не решил."
    # DOCX 3.0: абзац 1853
    ns_semyon "Наверное, пройдусь по лагерю, осмотрюсь."
    # DOCX 3.0: абзац 1854
    ns_nines "Тогда заглядывай в технический клуб."
    # DOCX 3.0: абзац 1854
    ns_nines "Если интересно, покажу, что у нас там есть."
    # DOCX 3.0: абзац 1855
    ns_semyon "Может, и зайду."
    # DOCX 3.0: абзац 1856
    ns_sixo "А я тогда к клумбе."
    # DOCX 3.0: абзац 1857
    "Она подняла поднос."
    # DOCX 3.0: абзац 1858
    ns_sixo "Только сначала посуду отнесу."
    # DOCX 3.0: абзац 1859
    ns_nines "Хорошо."
    # DOCX 3.0: абзац 1859
    ns_nines "Я тоже сейчас пойду."
    # DOCX служебная ремарка, абзац 1860: Спрайт: к столу подходит 2B (спокойная, деловая)
    # DOCX 3.0: абзац 1861
    "Я уже собирался встать, когда рядом с нашим столом остановилась 2B."
    # DOCX 3.0: абзац 1862
    "Она подошла ровно настолько, чтобы мы все подняли головы."
    show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 1863
    ns_twob "9S, командующая просила проверить громкоговоритель на площади."
    # DOCX 3.0: абзац 1864
    ns_twob "Во время утреннего объявления пропадал звук."
    # DOCX 3.0: абзац 1865
    "9S перестал складывать посуду и сразу переключился на рабочий режим."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1866
    ns_nines "Совсем пропадал или периодически?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 1867
    ns_twob "Периодически."
    # DOCX 3.0: абзац 1867
    ns_twob "Особенно когда прибавляли громкость."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 1868
    "9S на мгновение задумался."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1869
    ns_nines "Хорошо."
    # DOCX 3.0: абзац 1869
    ns_nines "Возьму инструменты и посмотрю."
    # DOCX 3.0: абзац 1870
    "2B коротко кивнула."
    # DOCX 3.0: абзац 1871
    "Похоже, у технического клуба прибавилось работы ещё до десяти утра."
    # DOCX 3.0: абзац 1872
    "Я посмотрел на соседа."
    # DOCX 3.0: абзац 1873
    "Минуту назад он собирался просто перепаять свой приёмник, а теперь ему ещё и с лагерным громкоговорителем возиться."
    # DOCX 3.0: абзац 1874
    "2B перевела взгляд на меня."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 1875
    ns_twob "Семён, ты разместился?"
    # DOCX 3.0: абзац 1876
    ns_semyon "Да."
    # DOCX 3.0: абзац 1876
    ns_semyon "Вещи разобрал, с соседом познакомился."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 1877
    ns_twob "Проблемы возникли?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 1878: Спрайт: 9S — весело щурится
    # DOCX 3.0: абзац 1879
    "9S повернулся ко мне с хитрой улыбкой."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1880
    ns_nines "Ну что, возникли?"
    # DOCX 3.0: абзац 1881
    "Я глянул на него."
    # DOCX 3.0: абзац 1882
    ns_semyon "Пока терпимо."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1883
    ns_nines "Вот спасибо!"
    # DOCX 3.0: абзац 1884
    "2B посмотрела на нас обоих — спокойно, без малейшей реакции на шутку."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 1885
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 1885
    ns_twob "Если что-нибудь потребуется, сообщи командующей или мне."
    # DOCX 3.0: абзац 1886
    ns_semyon "Договорились."
    # DOCX служебная ремарка, абзац 1887: Спрайт: 2B кивает и уходит к выходу из столовой
    # DOCX 3.0: абзац 1888
    "Она кивнула и пошла к выходу."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1889
    "Я проводил её взглядом."
    # DOCX 3.0: абзац 1890
    "Даже обычное «если что, обращайся» звучало у неё как пункт из должностной инструкции."
    # DOCX 3.0: абзац 1891
    "Впрочем, жаловаться глупо."
    # DOCX 3.0: абзац 1892
    "По крайней мере, понятно, к кому идти, если в этом лагере вдруг снова начнёт твориться какая-нибудь чертовщина."
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1893
    "9S поднял свой поднос."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1894
    ns_nines "Ну вот."
    # DOCX 3.0: абзац 1894
    ns_nines "Планов на утро прибавилось."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 1895
    ns_sixo "Только не забудь про приёмник!"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1896
    ns_nines "Не забуду."
    # DOCX 3.0: абзац 1897
    "Я допил остатки чая и тоже поднялся из-за стола."
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1898
    "Знакомство с новым отрядом шло куда быстрее, чем я ожидал."
    # DOCX 3.0: абзац 1899
    "И, судя по всему, просто проваляться всю неделю в сторонке мне и в этой смене не дадут."
    jump ns_ed_1_01202
