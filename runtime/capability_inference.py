"""Conservative tool capability hints. Inference is not permission or verification."""
from __future__ import annotations
import re
from typing import Any

_RULES = [
 ("web.search", r"\b(search|query|serp|поиск|искать)\b", r"\b(web|browser|internet|url|http|сайт|интернет|веб)\b"),
 ("web.read", r"\b(open|fetch|read|browse|visit|открой|прочитай|загрузи)\b", r"\b(web|browser|url|http|page|страниц|сайт|веб)\b"),
 ("files.read", r"\b(read|get|download|parse|extract|прочитай|скачать|извлеч)\b", r"\b(file|document|pdf|docx|csv|xlsx|файл|документ)\b"),
 ("files.write", r"\b(write|create|save|upload|move|delete|edit|создай|сохрани|удали|измени)\b", r"\b(file|document|folder|directory|файл|документ|папк)\b"),
 ("mail.read", r"\b(search|get|read|list)\b", r"\b(email|mail|inbox|письм|почт)\b"),
 ("mail.send", r"\b(send|reply|forward|draft|отправ|ответь|перешли)\b", r"\b(email|mail|message|письм|почт)\b"),
 ("calendar.read", r"\b(list|get|read|find|search)\b", r"\b(calendar|event|schedule|meeting|календар|событи|встреч)\b"),
 ("calendar.write", r"\b(create|update|delete|schedule|создай|измени|удали|заплан)\b", r"\b(calendar|event|schedule|meeting|календар|событи|встреч)\b"),
 ("database.read", r"\b(select|query|read|fetch|list)\b", r"\b(database|sql|table|таблиц|баз[аеы])\b"),
 ("database.write", r"\b(insert|update|delete|write|execute)\b", r"\b(database|sql|table|таблиц|баз[аеы])\b"),
 ("code.execute", r"\b(run|execute|test|compile|выполн|тест)\b", r"\b(code|script|python|shell|command|код|скрипт|команд)\b"),
 ("image.analyze", r"\b(analy[sz]e|inspect|recognize|ocr|распозн|анализ)\b", r"\b(image|photo|picture|visual|изображ|фото|картин)\b"),
 ("image.generate", r"\b(generate|create|draw|render|создай|нарисуй|сгенер)\b", r"\b(image|picture|illustration|изображ|картин|иллюстрац)\b"),
 ("media.transcribe", r"\b(transcrib|caption|transcript|распозн|транскриб)\b", r"\b(audio|video|speech|sound|аудио|видео|реч)\b"),
 ("spreadsheet.read", r"\b(read|inspect|parse|analy[sz]e|прочитай|анализ)\b", r"\b(spreadsheet|workbook|xlsx|csv|таблиц|эксел)\b"),
 ("spreadsheet.write", r"\b(write|create|edit|update|создай|запиши|измени)\b", r"\b(spreadsheet|workbook|xlsx|csv|таблиц|эксел)\b"),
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
