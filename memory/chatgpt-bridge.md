<!-- project-memory snapshot
project: chatgpt-bridge
slug: chatgpt-bridge
generated: 2026-11-22T17:45:00Z
memory_sha256: c60a622806ba453bf6b1a7b7308ae05abe240cfda5aff1bd5a5ad027327386fa
header_sha256: 1fe2684a5d7450709b2b83cbf40cdb8f18e7e3b1a92e5178f6d7c99d4ecfb129
sections: 3
pending_notes: 0
oldest_pending_days: 0.0
source: local project memory, promoted by the owner
-->

## Цель
Мост между Hermes и ChatGPT без API-ключа: инструкции задают правила, снимок памяти задаёт факты, ChatGPT отвечает по фиксированной форме.

## Решения
- Транспорт знания — репозиторий: снимки памяти лежат рядом со Skill, читаются через GitHub-коннектор.
- Запись от модели не действует сама: предложения попадают в карантин и переносятся человеком с провенансом.
- Никаких MCP-серверов, ключей и фоновых процессов в рантайме.

## Открытые вопросы
- Нужен ли двусторонний контур (заявка от ChatGPT к Hermes) и в какой форме: PR-текст от модели или отдельный канал.
