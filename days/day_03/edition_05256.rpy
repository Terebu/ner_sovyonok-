# -*- coding: utf-8 -*-
label ns_ed_3_05256:
    pass
    $ save_name = "D3-07B — Мне всё ещё страшно"
    $ ns_d1_scene_name = "D3-07B — Мне всё ещё страшно"
    $ ns_v611_scene = "D3-07B"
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
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "За спиной послышался скрип двери."
    "Я обернулся."
    "9S вышел на крыльцо и осторожно прикрыл за собой дверь."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Пойдём?"
    "Я убрал левую руку с перил."
    ns_semyon "Да."
    ns_semyon "Хочется уже домой."
    "Мы спустились по ступенькам и направились по освещённой аллее к жилым домикам."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Некоторое время мы шли молча."
    "Девятка держался рядом, не пытаясь завести разговор."
    "Когда мы проходили под очередным фонарём, я заметил, что он перебирает пальцами короткий ремешок, выглядывавший из внутреннего кармана его куртки."
    "Я узнал ремешок того самого прибора, которым он пользовался возле металлического шкафа."
    "Несколько шагов я наблюдал за его рукой, пока наконец не решился заговорить."
    ns_semyon "Девятка, можешь убрать его?"
    "Он остановился."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Что?"
    "Я указал на ремешок."
    ns_semyon "Прибор."
    ns_semyon "Не хочу сейчас его видеть."
    "9S посмотрел на собственную руку."
    $ ns_reveal_name('nines')
    ns_nines "А…"
    ns_nines "Конечно."
    "Он убрал ремешок внутрь кармана и застегнул его."
    $ ns_reveal_name('nines')
    ns_nines "Так нормально?"
    ns_semyon "Да."
    ns_semyon "Спасибо."
    "Мы продолжили путь."
    "Возле очередного фонаря я посмотрел на своё перевязанное запястье."
    ns_semyon "Знаешь, я ведь действительно благодарен тебе за то, что ты помог мне выбраться оттуда."
    "Девятка повернул голову."
    ns_semyon "Просто от этого вопросов меньше не стало."
    "Я помолчал, подбирая слова."
    ns_semyon "И мне всё ещё страшно."
    "9S остановился вместе со мной."
    $ ns_reveal_name('nines')
    ns_nines "Из-за того, что произошло на дорожке?"
    ns_semyon "В том числе."
    ns_semyon "Я сейчас иду по ней и постоянно думаю, что за следующим фонарём опять может оказаться тот город."
    "Я посмотрел вперёд."
    ns_semyon "Хотя понимаю, что это уже, наверное, глупо."
    $ ns_reveal_name('nines')
    ns_nines "Не думаю."
    "Он проследил за моим взглядом."
    $ ns_reveal_name('nines')
    ns_nines "Я не могу обещать, что знаю, почему это произошло."
    ns_nines "Но могу сейчас дойти с тобой до домика."
    ns_nines "А завтра вместе пойдём к Белой."
    $ ns_reveal_name('nines')
    ns_nines "И свет оставим включённым, как ты просил."
    "Я медленно выдохнул."
    ns_semyon "Спасибо."
    "Он не стал добавлять ничего ещё."
    "Впереди между деревьями показалась крыша нашего домика."
    "Я остановился на секунду, прислушиваясь к звукам ночного лагеря."
    "Затем посмотрел на Девятку."
    ns_semyon "Ну что, осталось совсем немного?"
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    "Я первым сделал шаг."
    "Девятка поравнялся со мной, и мы продолжили путь домой."
    jump ns_ed_3_05693
    jump ns_ed_3_05310
