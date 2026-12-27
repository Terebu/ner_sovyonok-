# Источник и сопоставление текста

Текущий источник — NieR_Sovyonok_Literary_Revision_3.0_Master.docx. SHA-256: `6fe4fe690a6aba962eb1a9c4acf6e2054ea4f58013074c8d2ac24811c8cd90ed`.

Полная карта всех 225 сцен, файлов и абзацев — [SCENE_INDEX.md](SCENE_INDEX.md). Машинная карта — [scene_map.json](../audit/literary_revision_3_0/scene_map.json). Номера абзацев считают w:p в теле DOCX с единицы, включая пустые абзацы.

Первые 67 глав сопоставлены с прежними scene-файлами по границам глав, выборов, вариантов и 97 существующих условий. 29 новых условных блоков используют прежние флаги решений. Сценические команды сохранены в прежнем порядке; проверка — [preserved_commands.json](../audit/literary_revision_3_0/preserved_commands.json).

Дни 4–5 преобразованы в обычные Ren’Py menu/if/jump, без runtime-интерпретатора. Служебные ремарки — комментарии, надписи терминала и текст документа показаны отдельными native Text. По прежнему согласованию 21O не носит очки; список естественных замен — [canon_21o_edits.json](../audit/literary_revision_3_0/canon_21o_edits.json). Предыдущая карта сохранена в Git.
