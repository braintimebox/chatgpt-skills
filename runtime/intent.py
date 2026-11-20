"""Deterministic explicit activation gate for optional external ecosystem research."""
from __future__ import annotations
import re

_NAME = re.compile(r"\bcapability\s+expansion\b", re.I)
_TARGET = re.compile(r"\b(skills?|mcp|plugins?|tools? ecosystem|open[- ]source tools?|external integrations?|third[- ]party tools?|внешн\w* (?:инструмент\w*|решени\w*|интеграц\w*)|открыт\w* (?:skill\w*|инструмент\w*|решени\w*)|mcp[- ]сервер\w*|плагин\w*|скилл\w*|интеграц\w*)\b", re.I)
_ACTION = re.compile(r"\b(find|search|discover|research|compare|recommend|evaluate|list|найди|поищи|исследуй|сравни|подбери|порекомендуй|оцени|перечисли|знайди|пошукай|досліди|порівняй|підбери|wyszukaj|znajdź|porównaj|poleć)\b", re.I)

def is_explicit_capability_expansion_request(request: str) -> bool:
    text = str(request or "")
    return bool(_NAME.search(text) or (_TARGET.search(text) and _ACTION.search(text)))
