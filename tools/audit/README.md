# Повторение исходного аудита RC4.2

Эти утилиты читают активные RPY и индекс установленного RPA; они не меняют сценарий или медиа. Нужны Python 3.10+ и Pillow для чтения размеров PNG/WebP. Нативный Lint выполняется отдельно установленным Ren’Py.

Из корня мода:

```powershell
python -X utf8 tools/audit/scan_functions.py "$PWD" audit/refactor_rc4
python -X utf8 tools/audit/scan_resources.py "$PWD" audit/refactor_rc4
python -X utf8 tools/audit/build_function_reference.py audit/refactor_rc4 "$PWD"
python -X utf8 tools/audit/build_call_graph.py "$PWD" audit/refactor_rc4
```

`scan_functions` сохраняет определения, сигнатуры, прямые записи store, engine calls и текстовые ссылки. `build_function_reference` добавляет проверенные вручную назначения/категории и формирует FUNCTION_AUDIT/API_REFERENCE. Неизвестная новая функция останавливает генерацию: её надо классифицировать, а не пропустить. После реализации рефакторинга описание и ожидаемые сигнатуры нужно обновить вместе с кодом.

`scan_resources` учитывает порядок переопределений фоновых image-тегов, наличие файлов в установленном `archive.rpa`, использование ключей в days и декодированные размеры слоёв CG. Расчёт RGBA не заменяет реального измерения памяти.

`build_call_graph` строит статические рёбра jump/call и сверяет список семи направлений/40 сцен с планами тестов. Он не доказывает достижимость каждого условного пути и не разрешает удалять callbacks, engine methods или узлы старых сохранений. Подробности ограничений — REFACTOR_REPORT.md.

Baseline Lint:

```powershell
& 'D:/stean/steamapps/common/Everlasting Summer/lib/windows-x86_64/python.exe' 'D:/stean/steamapps/common/Everlasting Summer/Everlasting Summer.py' 'D:/stean/steamapps/common/Everlasting Summer' lint
```

Исходный `baseline_lint.txt` сохраняется как доказательство состояния до правок и не перезаписывается новым финальным прогоном. Новые результаты писать отдельным файлом. Exit 0 сам по себе не означает отсутствие сообщений Lint.
