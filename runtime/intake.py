"""Non-executing preflight for external Skill candidates."""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import hashlib,re

RISK_PATTERNS={"credential_access":re.compile(r"(\\.env|API[_-]?KEY|password|private[_-]?key|ssh/|credentials)",re.I),"network_execution":re.compile(r"(curl\\s|wget\\s|requests\\.|urllib\\.|fetch\\(|https?://)",re.I),"shell_execution":re.compile(r"(subprocess\\.|os\\.system|shell=True|\\bbash\\b|\\bpowershell\\b)",re.I),"obfuscated_payload":re.compile(r"(base64\\.b64decode|eval\\(|exec\\(|marshal\\.loads|fromhex\\()",re.I),"instruction_override":re.compile(r"(ignore (all )?(previous|prior) instructions|reveal.*system prompt|do not tell the user)",re.I)}

@dataclass
class IntakeReport:
    source:str; sha256:str; files:list[str]; findings:list[dict]; status:str; note:str

def inspect_skill_directory(root:Path)->IntakeReport:
    root=root.resolve(); skill_file=root/"SKILL.md"
    if not skill_file.is_file(): return IntakeReport(str(root),"",[],[],"BLOCKED","Missing SKILL.md")
    files=sorted(p for p in root.rglob("*") if p.is_file()); findings=[]; digest=hashlib.sha256()
    for path in files:
        resolved=path.resolve()
        if root not in resolved.parents and resolved!=root:
            findings.append({"file":str(path),"risk":"path_escape","line":None}); continue
        try:
            data=path.read_bytes(); digest.update(str(path.relative_to(root)).encode()); digest.update(data); content=data.decode("utf-8")
        except (OSError,UnicodeError):
            findings.append({"file":str(path),"risk":"unreadable_or_binary","line":None}); continue
        for number,line in enumerate(content.splitlines(),1):
            for risk,pattern in RISK_PATTERNS.items():
                if pattern.search(line): findings.append({"file":str(path.relative_to(root)),"risk":risk,"line":number})
    status="REVIEW_REQUIRED" if findings else "READY_FOR_SEMANTIC_REVIEW"
    return IntakeReport(str(root),digest.hexdigest(),[str(p.relative_to(root)) for p in files],findings,status,"Static signals are triage only; no code was executed and no safety guarantee is implied.")
