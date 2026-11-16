# CHANGELOG — v9.3

## v9.3 — Modular Project Library
- Перестроена схема ID: category namespace + расширяемый ID документа.
- `00_LINKS.md` объединяет навигацию и каталог, чтобы не расходовать отдельный Project file на дублирующий индекс.
- 9 Task Skills вынесены в отдельные плоские файлы `2000–2008`.
- 9 Profiles вынесены в отдельные файлы `3000–3008`.
- Восстановлены полные рабочие инструкции для Kitchen Assistant, Nutrition Photo, Biohacking, OLX, Semantic Burning Architect, Clickbait Core и English Coach на основе предоставленных промптов/описаний.
- Добавлен отдельный Clickbait Communication, не смешанный с системным анализом и CORE.
- Добавлены Workflows, Evaluation/Regression Tests и Glossary/Compatibility.
- Project Router требует фактического чтения полного целевого файла и запрещает ложные заявления об активации.
- Документированы ограничения ChatGPT Projects и неподдерживаемый `image_group` синтаксис.
- Библиотека предназначена только для ChatGPT Projects; не является native Skill runtime.

## Статус
**Release candidate.** ZIP и структура файлов проверяются автоматически; поведенческая проверка retrieval и adherence должна быть проведена внутри целевого ChatGPT Project.