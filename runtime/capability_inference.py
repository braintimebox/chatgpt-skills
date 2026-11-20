"""Conservative tool capability hints. Inference is not permission or verification."""
from __future__ import annotations
import re
from typing import Any

_RULES = [
 ("web.search", r"\b(search|query|serp|поиск\w*|искать\w*)\b", r"\b(web|browser|internet|url|http|сайт\w*|интернет\w*|веб)\b"),
 ("web.read", r"\b(open|fetch|read|browse|visit|открой\w*|прочитай\w*|загрузи\w*)\b", r"\b(web|browser|url|http|page|страниц\w*|сайт\w*|веб)\b"),
 ("files.read", r"\b(read|get|download|parse|extract|прочитай\w*|скача\w*|извлеч\w*)\b", r"\b(file|document|pdf|docx|csv|xlsx|файл\w*|документ\w*)\b"),
 ("files.write", r"\b(write|create|save|upload|move|delete|edit|создай\w*|сохрани\w*|удали\w*|измени\w*)\b", r"\b(file|document|folder|directory|файл\w*|документ\w*|папк\w*)\b"),
 ("mail.read", r"\b(search|get|read|list|найди\w*|прочитай\w*)\b", r"\b(email|mail|inbox|письм\w*|почт\w*)\b"),
 ("mail.send", r"\b(send|reply|forward|draft|отправ\w*|ответ\w*|перешл\w*)\b", r"\b(email|mail|message|письм\w*|почт\w*)\b"),
 ("calendar.read", r"\b(list|get|read|find|search|найди\w*|прочитай\w*)\b", r"\b(calendar|event|schedule|meeting|календар\w*|событи\w*|встреч\w*)\b"),
 ("calendar.write", r"\b(create|update|delete|schedule|создай\w*|измени\w*|удали\w*|заплан\w*)\b", r"\b(calendar|event|schedule|meeting|календар\w*|событи\w*|встреч\w*)\b"),
 ("database.read", r"\b(select|query|read|fetch|list|прочитай\w*)\b", r"\b(database|sql|table|таблиц\w*|баз[аеы]\w*)\b"),
 ("database.write", r"\b(insert|update|delete|write|execute|измени\w*|удали\w*)\b", r"\b(database|sql|table|таблиц\w*|баз[аеы]\w*)\b"),
 ("code.execute", r"\b(run|execute|test|compile|выполн\w*|тест\w*)\b", r"\b(code|script|python|shell|command|код\w*|скрипт\w*|команд\w*)\b"),
 ("image.analyze", r"\b(analy[sz]e|inspect|recognize|ocr|распозн\w*|анализ\w*)\b", r"\b(image|photo|picture|visual|изображ\w*|фото\w*|картин\w*)\b"),
 ("image.generate", r"\b(generate|create|draw|render|создай\w*|нарисуй\w*|сгенер\w*)\b", r"\b(image|picture|illustration|изображ\w*|картин\w*|иллюстрац\w*)\b"),
 ("media.transcribe", r"\b(transcrib\w*|caption|transcript|распозн\w*|транскриб\w*)\b", r"\b(audio|video|speech|sound|аудио|видео|реч\w*)\b"),
 ("spreadsheet.read", r"\b(read|inspect|parse|analy[sz]e|прочитай\w*|анализ\w*)\b", r"\b(spreadsheet|workbook|xlsx|csv|таблиц\w*|эксел\w*)\b"),
 ("spreadsheet.write", r"\b(write|create|edit|update|создай\w*|запиши\w*|измени\w*)\b", r"\b(spreadsheet|workbook|xlsx|csv|таблиц\w*|эксел\w*)\b"),
]

def _schema_text(value: Any, depth: int = 0) -> str:
    if depth > 8: return ""
    if isinstance(value, dict):
        return " ".join(str(k) + " " + _schema_text(v, depth + 1) for k, v in value.items())
    if isinstance(value, list):
        return " ".join(_schema_text(v, depth + 1) for v in value[:100])
    return value if isinstance(value, str) else ""

def infer_capabilities(tool: dict[str, Any]) -> list[dict[str, str]]:
    schema = tool.get("inputSchema") or tool.get("input_schema") or {}
    text = " ".join((str(tool.get("name", "")), str(tool.get("description", "")),
                     _schema_text(schema)))[:20000].lower()
    found = {}
    for capability, action_pattern, domain_pattern in _RULES:
        action = re.search(action_pattern, text, re.I)
        domain = re.search(domain_pattern, text, re.I)
        if action and domain:
            found.setdefault(capability, {"capability": capability, "basis": "schema_inference",
                "confidence": "medium", "evidence": action.group(0) + " + " + domain.group(0)})
    return list(found.values())

def enrich_tool_metadata(tools: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result = []
    for tool in tools:
        item = dict(tool)
        item["inferred_capabilities"] = infer_capabilities(item)
        result.append(item)
    return result
