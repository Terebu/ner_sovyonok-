# Пробная обработка музыки ASNAM

Это кандидаты для прослушивания, не обещание удаления всех искажений. В действующем моде записи пока не подменены: на контрольных пиках adeclip не подтвердил обычный клиппинг. Встроенные генеративные артефакты и перегруз конкретных колонок этими измерениями не диагностируются.

Во всех A/B-файлах: первые 14 секунд — исходник, затем 1 секунда тишины, затем 14 секунд обработанной версии. Средний уровень самих отрывков выровнен по LUFS; фрагменты выбраны по высоким пикам, не по подтверждённому на слух хрипу.

Обработка: осторожный adeclip (t=12), срез ниже 28 Гц, oversampled lookahead limiter −3 dB без автоусиления; рабочий мастер −20.3 LUFS. Нет шумоподавления, удаления шороха и широкого приглушения верхних частот. Исходные MP3 не изменены. 0 отсечённых выходных пиков не означает отсутствие слышимых искажений.

| Трек | Полная копия | Сравнение | Начало фрагмента | LUFS после | True peak после |
|---|---|---|---|---:|---:|
| The_Unremembered_Hours | [The_Unremembered_Hours_peak_safe.ogg](The_Unremembered_Hours_peak_safe.ogg) | [A/B](The_Unremembered_Hours_AB.wav) | 2:18 | -20.28 | -9.36 dBTP |
| Late_August_Peace | [Late_August_Peace_peak_safe.ogg](Late_August_Peace_peak_safe.ogg) | [A/B](Late_August_Peace_AB.wav) | 2:03 | -20.26 | -10.76 dBTP |
| The_Porch_at_Twilight | [The_Porch_at_Twilight_peak_safe.ogg](The_Porch_at_Twilight_peak_safe.ogg) | [A/B](The_Porch_at_Twilight_AB.wav) | 1:55 | -20.27 | -10.82 dBTP |
| The_Porch_Duet | [The_Porch_Duet_peak_safe.ogg](The_Porch_Duet_peak_safe.ogg) | [A/B](The_Porch_Duet_AB.wav) | 0:59 | -20.28 | -10.39 dBTP |

Источник описания фильтров: https://ffmpeg.org/ffmpeg-filters.html#adeclip и https://ffmpeg.org/ffmpeg-filters.html#alimiter. Перед подменой в моде нужно оценить слышимый результат, особенно места, которые пользователь считает проблемными.
