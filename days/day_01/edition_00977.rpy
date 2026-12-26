# -*- coding: utf-8 -*-
label ns_ed_1_00977:
    pass
    $ save_name = "Сцена 2. За одним столом"
    $ ns_d1_scene_name = "Сцена 2. За одним столом"
    $ ns_v611_scene = "Сцена 2. За одним столом"
    # Музыкальный акцент: Завтрак: оставить разговоры и столовую.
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
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 1614: Фон: ext_dining_hall_near_day — крыльцо столовой «Совёнка», солнечное утро (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 1615: Спрайт: у входа стоит 2B (спокойная, собранная, в пионерской форме, без повязки)
    # DOCX 3.0: абзац 1616
    "К столовой мы подошли уже втроём."
    # DOCX 3.0: абзац 1617
    "Возле входа стояла 2B."
    # DOCX 3.0: абзац 1618
    "Она заметила нас ещё до того, как мы поднялись по ступенькам, и перевела взгляд на 6O."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 1619
    ns_twob "Ты закончила с цветами?"
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.28)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX служебная ремарка, абзац 1620: Спрайт: 6O — оживлённая, радостная
    # DOCX 3.0: абзац 1621
    ns_sixo "Да!"
    # DOCX 3.0: абзац 1621
    ns_sixo "Кстати, представляешь, ещё два распустились!"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 1622
    ns_twob "Хорошо."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 1623
    ns_sixo "Я тебе потом покажу!"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 1624
    ns_twob "Если будет время."
    # DOCX 3.0: абзац 1625
    "На долю секунды улыбка 6O дрогнула, но она тут же бодро кивнула — сделала вид, что ответ её вполне устраивает, — и пошла к двери."
    # DOCX 3.0: абзац 1626
    "9S придержал створку, пропуская её внутрь, а потом придержал дверь и для меня."
    # DOCX 3.0: абзац 1627
    "Я оглянулся на 2B."
    # DOCX 3.0: абзац 1628
    "Она уже шла следом, всё так же ровно и спокойно."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX служебная ремарка, абзац 1629: Переход: dissolve
    # DOCX служебная ремарка, абзац 1630: Фон: int_dining_hall_day — зал столовой «Совёнка», утро (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 1631: Амбиент: шум столовой — звон ложек и гранёных стаканов, гул голосов, редкий смех
    # DOCX служебная ремарка, абзац 1632: Музыка: бодрая дневная тема столовой
    # DOCX 3.0: абзац 1633
    "Внутри стоял привычный утренний гул."
    # DOCX 3.0: абзац 1634
    "За длинными столами сидели пионеры, звенели ложки, кто-то просил передать хлеб, кто-то перекрикивался через проход."
    # DOCX 3.0: абзац 1635
    "И всё это накрывал знакомый до последней ноты запах лагерного завтрака."
    # DOCX 3.0: абзац 1636
    "Манная каша."
    # DOCX 3.0: абзац 1637
    "Вот уж кто пережил полную смену состава, все перестановки и вообще никуда не собирался уходить."
    # DOCX 3.0: абзац 1638
    "Наша бессмертная манка."
    # DOCX 3.0: абзац 1639
    "Я усмехнулся."
    # DOCX 3.0: абзац 1640
    "Не хватало ещё, чтобы она тоже начала представляться каким-нибудь индексом вроде «Каша-01»."
    # DOCX 3.0: абзац 1641
    "Мы подошли к раздаче."
    # DOCX 3.0: абзац 1642
    "Я взял тарелку каши, пару кусков хлеба с маслом и стакан чая."
    # DOCX 3.0: абзац 1643
    "Работница столовой поставила передо мной поднос, и я аккуратно подхватил его обеими руками."
    # DOCX 3.0: абзац 1644
    "Пока мы шли вдоль столов, я заметил несколько свободных мест у окна, но 9S кивнул куда-то вглубь зала."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1645
    ns_nines "О, там места есть!"
    # DOCX 3.0: абзац 1645
    ns_nines "Пойдём."
    # DOCX 3.0: абзац 1646
    "Я пошёл за ним."
    # DOCX 3.0: абзац 1647
    "За столом, к которому мы свернули, сидели две девушки."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 1648: Новый спрайт (нет в оригинальном БЛ): Девола — рыжеволосая девушка с зелёными глазами и распущенными по плечам волосами, с живой, чуть насмешливой улыбкой; одета в стандартную пионерскую форму «Совёнка» (белая рубашка, красный галстук, тёмно-синяя юбка), без боевых элементов
    # DOCX служебная ремарка, абзац 1649: Новый спрайт (нет в оригинальном БЛ): Попола — сестра-близнец Деволы с теми же чертами лица и зелёными глазами, но длинные рыжие волосы аккуратно собраны; спокойное внимательное выражение лица; одета в стандартную пионерскую форму «Совёнка»
    # DOCX 3.0: абзац 1650
    "Обе рыжие, с зелёными глазами и настолько одинаковыми лицами, что я на шаг притормозил."
    # DOCX 3.0: абзац 1651
    "Отличались они в основном причёсками."
    # DOCX 3.0: абзац 1652
    "У одной волосы свободно лежали на плечах, у другой были аккуратно собраны."
    # DOCX 3.0: абзац 1653
    "Близняшки."
    # DOCX 3.0: абзац 1654
    "9S остановился возле стола."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1655
    ns_nines "Доброе утро!"
    # DOCX 3.0: абзац 1655
    ns_nines "Можно к вам?"
    # DOCX 3.0: абзац 1656
    "Девушка с распущенными волосами оглядела свободные стулья."
    # DOCX 3.0: абзац 1657
    ns_devola "Если места хватит."
    # DOCX 3.0: абзац 1658
    "Её соседка тут же подвинула свою тарелку ближе к себе, освобождая край стола."
    # DOCX 3.0: абзац 1659
    ns_popola "Конечно, садитесь."
    # DOCX 3.0: абзац 1660
    "Я поставил поднос и сел напротив них."
    # DOCX 3.0: абзац 1661
    "9S устроился рядом со мной, а 6O заняла последний свободный стул."
    # DOCX 3.0: абзац 1662
    "Девушка с распущенными волосами положила ложку на край тарелки и с интересом посмотрела на меня."
    # DOCX 3.0: абзац 1663
    ns_devola "А тебя я раньше не видела."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1664
    ns_nines "Это Семён."
    # DOCX 3.0: абзац 1664
    ns_nines "Наш новенький."
    # DOCX 3.0: абзац 1665
    ns_semyon "Доброе утро."
    # DOCX 3.0: абзац 1666
    ns_devola "Доброе."
    # DOCX 3.0: абзац 1666
    ns_devola "Я Девола."
    # DOCX 3.0: абзац 1667
    "Она легко толкнула локтем сидевшую рядом сестру."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1668
    ns_devola "А это моя сестра."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1669
    ns_popola "Попола."
    # DOCX 3.0: абзац 1669
    ns_popola "Приятно познакомиться, Семён."
    # DOCX 3.0: абзац 1670
    "Я перевёл взгляд с одной на другую."
    # DOCX 3.0: абзац 1671
    ns_semyon "Взаимно."
    # DOCX 3.0: абзац 1672
    "Девола и Попола."
    # DOCX 3.0: абзац 1673
    "Наконец-то нормальные имена — без цифр и латинских букв."
    # DOCX 3.0: абзац 1674
    "Правда, появилась другая проблема: если не смотреть на причёску, отличить их с первого раза будет непросто."
    # DOCX 3.0: абзац 1675
    "Девола сразу поймала мой взгляд, бегающий между ними."
    $ ns_reveal_name('devola')
    # DOCX служебная ремарка, абзац 1676: Спрайт: Девола — лукаво усмехается
    # DOCX 3.0: абзац 1677
    ns_devola "Уже пытаешься запомнить, кто из нас кто?"
    # DOCX 3.0: абзац 1678
    ns_semyon "Стараюсь."
    # DOCX 3.0: абзац 1678
    ns_semyon "Пока получается не очень уверенно."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1679
    ns_devola "Ничего, привыкнешь."
    # DOCX 3.0: абзац 1679
    ns_devola "Хотя некоторые до сих пор путают."
    # DOCX 3.0: абзац 1680
    "Попола покосилась на сестру."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1681
    ns_popola "Особенно когда ты нарочно делаешь вид, что не заметила."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1682
    ns_devola "А что?"
    # DOCX 3.0: абзац 1682
    ns_devola "Человек со мной разговаривает."
    # DOCX 3.0: абзац 1682
    ns_devola "Зачем его перебивать?"
    # DOCX 3.0: абзац 1683
    "Попола только покачала головой и вернулась к завтраку."
    # DOCX 3.0: абзац 1684
    "Девола, вполне довольная своим ответом, тоже взялась за ложку."
    # DOCX 3.0: абзац 1685
    "Я последовал её примеру."
    # DOCX 3.0: абзац 1686
    "Каша оказалась неожиданно нормальной."
    # DOCX 3.0: абзац 1687
    "Даже без комочков — для лагерной кухни это почти рекорд."
    # DOCX 3.0: абзац 1688
    "Потом я сделал глоток чая и скривился."
    # DOCX 3.0: абзац 1689
    "Сахара в нём не было вообще."
    # DOCX 3.0: абзац 1690
    "Я оглядел наш стол."
    # DOCX 3.0: абзац 1691
    "Сахарницы нигде нет."
    # DOCX 3.0: абзац 1692
    "На соседнем столе тоже пусто."
    # DOCX 3.0: абзац 1693
    "Зато возле раздачи стояла большая миска с сахаром и пара общих ложек."
    # DOCX 3.0: абзац 1694
    "Идти недалеко, но каша уже остывала."
label ns_ed_1_01043:
    pass
    menu:
        "Сходить за сахаром":
            jump ns_ed_1_01046
        "Сначала съесть кашу":
            jump ns_ed_1_01092
label ns_ed_1_01046:
    pass
    $ ns_edition_flags['day1_sugar_help'] = 0
    # DOCX служебная ремарка, абзац 1695: CHOICE
    # DOCX служебная ремарка, абзац 1696: OPTION «Сходить за сахаром»
    # DOCX служебная ремарка, абзац 1697: OPTION «Сначала съесть кашу»
    # DOCX служебная ремарка, абзац 1698: END
    # DOCX служебная ремарка, абзац 1699: Вариант 1. Сходить за сахаром
    # DOCX 3.0: абзац 1700
    "Я посмотрел на свой стакан, потом на сахарницу у раздачи."
    # DOCX 3.0: абзац 1701
    "Ладно, лучше сразу разобраться с чаем, чем потом давиться пустым кипятком."
    # DOCX 3.0: абзац 1702
    ns_semyon "Сейчас вернусь."
    # DOCX 3.0: абзац 1703
    "9S подвинул стул, выпуская меня из-за стола."
    # DOCX 3.0: абзац 1704
    "Я взял стакан и пошёл к раздаче."
    # DOCX служебная ремарка, абзац 1705: Переход: dissolve
    # DOCX служебная ремарка, абзац 1706: Фон: int_dining_hall_day — зона раздачи в столовой, утро (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 1707: Новый спрайт (нет в оригинальном БЛ): A2 — девушка с длинными распущенными белыми волосами, подвёрнутыми рукавами белой пионерской рубашки и небрежно завязанным красным галстуком, тёмно-синяя юбка; без повязки и без боевого снаряжения; спокойный, настороженный взгляд
    # DOCX 3.0: абзац 1708
    "Возле сахарницы стояла ещё одна беловолосая девушка и насыпала сахар в свой стакан."
    # DOCX 3.0: абзац 1709
    "Я встал рядом и подождал, пока она закончит."
    # DOCX 3.0: абзац 1710
    "Она бросила в стакан две ложки и только после этого глянула на меня."
    hide ns_d1_nines
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1711
    "Длинные белые волосы свободно падали на спину."
    # DOCX 3.0: абзац 1712
    "Рукава рубашки были подвёрнуты до локтей, а красный галстук болтался куда небрежнее, чем у идеально выглаженной 2B."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1713
    ns_a2 "Тебе тоже?"
    # DOCX 3.0: абзац 1714
    ns_semyon "Ага."
    # DOCX 3.0: абзац 1715
    "Она положила ложку обратно и шагнула в сторону, освобождая место."
    # DOCX 3.0: абзац 1716
    ns_a2 "Давай."
    # DOCX 3.0: абзац 1717
    "Я придвинул стакан, насыпал сахара и размешал."
    # DOCX служебная ремарка, абзац 1718: Звук: звон ложки о гранёный стакан
    # DOCX 3.0: абзац 1719
    "Сделал небольшой глоток."
    # DOCX 3.0: абзац 1720
    "Вот теперь другое дело."
    # DOCX 3.0: абзац 1721
    "Девушка взяла свой стакан, но уходить сразу не стала."
    # DOCX 3.0: абзац 1722
    "Она смерила меня коротким внимательным взглядом."
    # DOCX 3.0: абзац 1723
    ns_a2 "Раньше тебя здесь не было."
    # DOCX 3.0: абзац 1724
    ns_semyon "Сегодня приехал."
    # DOCX 3.0: абзац 1725
    ns_a2 "Понятно."
    # DOCX 3.0: абзац 1726
    "Она уже развернулась к залу, и я решил всё-таки представиться — раз уж стоим рядом."
    # DOCX 3.0: абзац 1727
    ns_semyon "Кстати, Семён."
    # DOCX 3.0: абзац 1728
    "Девушка притормозила и глянула на меня через плечо."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 1729
    ns_a2 "A2."
    # DOCX 3.0: абзац 1730
    "Ну конечно."
    # DOCX 3.0: абзац 1731
    "Только я обрадовался, что пошли нормальные имена."
    # DOCX 3.0: абзац 1732
    ns_semyon "Приятно познакомиться."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 1733
    ns_a2 "Угу."
    # DOCX служебная ремарка, абзац 1734: Спрайт: A2 уходит к дальнему столику в глубине зала
    # DOCX 3.0: абзац 1735
    "Она развернулась и пошла к своему столу."
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1736
    "Я проводил её взглядом."
    # DOCX 3.0: абзац 1737
    "Не слишком разговорчивая — и держится особняком, подальше от общей компании."
    # DOCX 3.0: абзац 1738
    "Хотя, с другой стороны, заводить душевные беседы возле общей сахарницы и правда странно."
    # DOCX 3.0: абзац 1739
    "Я сюда завтракать пришёл, а не анкеты заполнять."
    # DOCX служебная ремарка, абзац 1740: Переход: dissolve
    # DOCX служебная ремарка, абзац 1741: Фон: int_dining_hall_day — стол Семёна, 9S, 6O, Деволы и Пополы
    # DOCX служебная ремарка, абзац 1742: Спрайт: 9S, 6O, Девола и Попола за столом
    # DOCX 3.0: абзац 1743
    "Я вернулся к нашему столу."
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1744
    "9S подвинулся, пропуская меня на место."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1745
    ns_nines "Ты уже с A2 познакомился?"
    # DOCX 3.0: абзац 1746
    "Я поставил стакан рядом с тарелкой."
    # DOCX 3.0: абзац 1747
    ns_semyon "Если обмен именами у сахарницы считается знакомством, то да."
    # DOCX 3.0: абзац 1748
    "Девола глянула в сторону дальнего стола, за которым в одиночку сидела A2."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1749
    ns_devola "Для неё это вполне полноценное знакомство."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1750
    ns_popola "Девола…"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1751
    ns_devola "А что?"
    # DOCX 3.0: абзац 1751
    ns_devola "Я же ничего плохого не сказала."
    # DOCX 3.0: абзац 1752
    "Я усмехнулся и вернулся к каше."
    # DOCX 3.0: абзац 1753
    "Похоже, в этом лагере даже две фразы у раздачи тут же становятся темой для обсуждения."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    jump ns_ed_1_01126
label ns_ed_1_01092:
    pass
    $ ns_edition_flags['day1_sugar_help'] = 1
    # DOCX служебная ремарка, абзац 1754: Вариант 2. Сначала съесть кашу
    # DOCX 3.0: абзац 1755
    "Я посмотрел на стакан с чаем и решил пока не вставать."
    # DOCX 3.0: абзац 1756
    "Ладно."
    # DOCX 3.0: абзац 1757
    "Чай никуда не денется, а есть остывшую манку — удовольствие на любителя."
    # DOCX 3.0: абзац 1758
    "Я взялся за ложку."
    # DOCX 3.0: абзац 1759
    "Девола тем временем отодвинула пустую тарелку и повернулась к сестре."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1760
    ns_devola "Попола, ты сегодня в медпункте до обеда?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1761
    ns_popola "Да."
    # DOCX 3.0: абзац 1761
    ns_popola "Надо ещё проверить, что у нас осталось из перевязочных материалов."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1762
    ns_devola "Тогда я с тобой."
    # DOCX 3.0: абзац 1762
    ns_devola "Я вчера в шкафу так и не разобралась."
    # DOCX 3.0: абзац 1763
    "Услышав про медпункт, я поднял глаза."
    # DOCX 3.0: абзац 1764
    ns_semyon "Так вы обе в медпункте работаете?"
    # DOCX 3.0: абзац 1765
    "Попола повернулась ко мне."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1766
    ns_popola "Да."
    # DOCX 3.0: абзац 1766
    ns_popola "Если что-нибудь понадобится, можешь обращаться к нам."
    # DOCX 3.0: абзац 1767
    "Девола придвинула к себе стакан."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1768
    ns_devola "Хотя лучше, конечно, чтобы ничего не понадобилось."
    # DOCX 3.0: абзац 1769
    ns_semyon "Почему?"
    # DOCX 3.0: абзац 1769
    ns_semyon "Плохо лечите?"
    # DOCX служебная ремарка, абзац 1770: Спрайт: Девола замирает со стаканом на долю секунды, затем быстро возвращает привычную усмешку
    # DOCX 3.0: абзац 1771
    "Девола замерла со стаканом в руке — буквально на долю секунды, но в лице у неё на мгновение пропала вся шутливость."
    # DOCX 3.0: абзац 1772
    "Попола бросила на сестру быстрый взгляд, но промолчала."
    # DOCX 3.0: абзац 1773
    "Девола тут же поставила стакан на стол и усмехнулась — уже снова легко и задорно."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1774
    ns_devola "Ну всё, Попола."
    # DOCX 3.0: абзац 1774
    ns_devola "Первый день, а нашу квалификацию уже ставят под сомнение."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 1775
    "Попола мягко улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1776
    ns_popola "Думаю, Семён просто пошутил."
    # DOCX 3.0: абзац 1777
    ns_semyon "Исключительно в научных целях."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1778
    ns_devola "Тогда ради науки можем провести полный медосмотр."
    # DOCX 3.0: абзац 1778
    ns_devola "Начнём с самого неприятного."
    # DOCX 3.0: абзац 1779
    "Я демонстративно положил ложку на край тарелки."
    # DOCX 3.0: абзац 1780
    ns_semyon "Я внезапно почувствовал себя абсолютно здоровым."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 1781: Спрайт: Девола смеётся
    # DOCX 3.0: абзац 1782
    "Девола рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 1783
    ns_devola "Вот видишь?"
    # DOCX 3.0: абзац 1783
    ns_devola "Уже помогло."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 1784
    "Даже 9S, который до этого спокойно ел свою кашу, не удержался от улыбки."
    # DOCX 3.0: абзац 1785
    "Попола посмотрела на сестру и покачала головой."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1786
    ns_popola "Не пугай человека."
    # DOCX 3.0: абзац 1786
    ns_popola "Он к нам потом и правда не придёт."
    # DOCX 3.0: абзац 1787
    "Потом она повернулась ко мне уже серьёзно и спокойно."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 1788
    ns_popola "А если что-то случится, медпункт недалеко от площади."
    # DOCX 3.0: абзац 1788
    ns_popola "Заходи в любое время."
    # DOCX 3.0: абзац 1789
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 1789
    ns_semyon "Буду знать."
    # DOCX 3.0: абзац 1790
    "Я вернулся к завтраку."
    # DOCX 3.0: абзац 1791
    "Шутки у местного медперсонала бодрые, ничего не скажешь."
    # DOCX 3.0: абзац 1792
    "Правда, та короткая заминка Деволы мне запомнилась — слишком уж резко она напряглась на простую шутку, прежде чем отбить её смехом."
    # DOCX 3.0: абзац 1793
    "Доев кашу, я вспомнил про чай."
    # DOCX 3.0: абзац 1794
    "Взял стакан и сходил к раздаче за сахаром."
    # DOCX 3.0: абзац 1795
    "Возле сахарницы уже никого не было, так что я спокойно кинул две ложки, размешал и вернулся за стол."
    # DOCX 3.0: абзац 1796
    "Вот теперь завтрак можно считать состоявшимся."
    jump ns_ed_1_01126
    jump ns_ed_1_01126
