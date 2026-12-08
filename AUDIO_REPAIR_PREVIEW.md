# Пробная обработка пиков ASNAM — 06.12.2026

Проверены The Unremembered Hours, Late August Peace, The Porch at Twilight и The Porch Duet. Это диагностика и кандидаты для прослушивания. Устранение слышимого хрипа не подтверждено; действующие записи и настройки мода не заменялись.

В decoded float исходниках у трёх треков нет превышения 0 dBFS, у Duet — 27 отсчётов выше максимума, около 1:05. True peak исходников: −0.17 / −0.01 / −0.04 / +0.21 dBTP. Отсутствие текущих пиков не исключает искажения на более ранней стадии генерации/мастеринга. На полном материале adeclip с t=12 сообщил 0 найденных клиппированных отсчётов. Срезанные пики как причина общего хрипа не доказаны; шумы синтезатора и перегруз акустики этими проверками не определяются.

Созданы четыре полные OGG-копии: adeclip (t=12), highpass 28 Hz, лимитер −3 dB с lookahead/oversampling 4× и отключённым автоусилением, итоговый уровень около −20.3 LUFS. На выходе true peak от −10.82 до −9.36 dBTP после калибровки/кодирования. Это обработка пиков и низкого баса, не подтверждённое восстановление генерированных тембров. Калибровка средних уровней сама по себе не считается устранением исходного искажения. В игровом миксе и на системном выходе новые кандидаты не проверялись, поскольку не подключены.

Четыре A/B WAV: 14 секунд исходника, 1 секунда тишины, 14 секунд обработанной версии. Средний уровень самих сравниваемых отрывков выровнен по LUFS, участок выбран по сильному пику. Начало исходных отрывков: 2:18 / 2:03 / 1:55 / 0:59 (точные значения — report.json). Это не отметки подтверждённого на слух дефекта.

Исходные MP3 в Downloads побайтно не изменены. Параметры, измерения и SHA256: audit/audio_peak_repair_preview. После слуховой оценки можно выбрать полезную обработку и подключить её штатными путями, не меняя архитектуру аудио.

Материалы для прослушивания:

- The_Unremembered_Hours: [A/B](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/audio_repair_preview/The_Unremembered_Hours_AB.wav>), [полная копия](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/audio_repair_preview/The_Unremembered_Hours_peak_safe.ogg>).
- Late_August_Peace: [A/B](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/audio_repair_preview/Late_August_Peace_AB.wav>), [полная копия](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/audio_repair_preview/Late_August_Peace_peak_safe.ogg>).
- The_Porch_at_Twilight: [A/B](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/audio_repair_preview/The_Porch_at_Twilight_AB.wav>), [полная копия](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/audio_repair_preview/The_Porch_at_Twilight_peak_safe.ogg>).
- The_Porch_Duet: [A/B](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/audio_repair_preview/The_Porch_Duet_AB.wav>), [полная копия](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/audio_repair_preview/The_Porch_Duet_peak_safe.ogg>).

[Все копии и сравнения одним архивом](<C:/Users/Admin/.codex/visualizations/2026/11/03/01a1a0ee-ee5f-7060-b480-6d3f46cc1362/ASNAM_peak_safe_preview.zip>).

Документация: [adeclip](https://ffmpeg.org/ffmpeg-filters.html#adeclip), [alimiter](https://ffmpeg.org/ffmpeg-filters.html#alimiter).
