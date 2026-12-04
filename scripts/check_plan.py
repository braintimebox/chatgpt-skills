"""Validate a plan as a structure, not as prose.

The process logic of a task is: a goal, acceptance criteria, and operations that turn inputs
into named artefacts, where every criterion is produced by some operation. That is a graph,
and a graph can be checked by code. The model writes the plan; the checker decides whether
the plan covers the goal.

    python3 scripts/check_plan.py plan.json

Exit codes: 0 the plan is structurally sound and covers every criterion,
            1 the plan is unsound (the reason is named, with the offending id),
            2 the file cannot be read or parsed.

What the model cannot do here is pass a plan that does not hang together: a criterion no
operation produces, an operation that consumes an artefact nobody produces, a duplicate id,
or a cycle are all rejected without judgement being involved.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

STATUSES = {"planned", "blocked", "done"}


def validate(plan: dict) -> list[str]:
    problems: list[str] = []

    goal = (plan.get("goal") or "").strip()
    if not goal:
        problems.append("goal is empty: a plan without a goal cannot cover anything")

    criteria = plan.get("criteria") or []
    if not criteria:
        problems.append("criteria is empty: nothing to verify the result against")
    for index, criterion in enumerate(criteria, start=1):
        if not (criterion.get("id") or "").strip():
            problems.append(f"criterion #{index} has no id")
        if not (criterion.get("check") or "").strip():
            problems.append(f"criterion #{index} has no check: it cannot be verified")
        if not (criterion.get("artifact") or "").strip():
            problems.append(f"criterion #{index} names no artifact: nothing can produce it")

    operations = plan.get("operations") or []
    if not operations:
        problems.append("operations is empty: the plan produces nothing")
        return problems

    produced: dict[str, int] = {}
    seen_ids: set[str] = set()

    for position, op in enumerate(operations):
        op_id = (op.get("id") or "").strip()
        if not op_id:
            problems.append(f"operation #{position + 1} has no id")
            continue
        if op_id in seen_ids:
            problems.append(f"duplicate operation id: {op_id}")
            continue
        seen_ids.add(op_id)

        produces = (op.get("produces") or "").strip()
        if not produces:
            problems.append(f"{op_id}: produces nothing, so no later step can depend on it")
        capability = (op.get("capability") or "").strip()
        if not capability:
            problems.append(f"{op_id}: names no capability, so it cannot be executed")
        check = (op.get("verify") or "").strip()
        if not check:
            problems.append(f"{op_id}: no verify step, so its result is asserted rather than checked")
        status = (op.get("status") or "planned").strip()
        if status not in STATUSES:
            problems.append(f"{op_id}: unknown status {status!r}")

        for need in op.get("consumes") or []:
            need = str(need).strip()
            if not need:
                problems.append(f"{op_id}: empty entry in consumes")
                continue
            if need == "request":
                continue
            if need not in produced:
                problems.append(
                    f"{op_id}: consumes {need!r}, which no earlier operation produces "
                    f"(known: {sorted(produced) or 'none'})"
                )
        if produces:
            produced[produces] = position

    for index, criterion in enumerate(criteria, start=1):
        artifact = (criterion.get("artifact") or "").strip()
        if artifact and artifact not in produced:
            problems.append(
                f"criterion #{index} ({criterion.get('id', '?')}) needs artifact {artifact!r}, "
                f"which no operation produces"
            )

    for criterion in criteria:
        needed_by_status = criterion.get("requires_status")
        if needed_by_status:
            for op in operations:
                if (op.get("produces") or "").strip() == (criterion.get("artifact") or "").strip():
                    if (op.get("status") or "planned") != needed_by_status:
                        problems.append(
                            f"criterion {criterion.get('id', '?')} requires its producer "
                            f"{(op.get('id') or '?')} to be {needed_by_status}, "
                            f"but it is {op.get('status') or 'planned'}"
                        )
    return problems


def load(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("plan")
    args = parser.parse_args(argv)
    try:
        plan = load(args.plan)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[BLOCKED] cannot read plan: {exc}")
        return 2

    problems = validate(plan)
    if problems:
        for line in problems:
            print(f"[FAIL] {line}")
        print(f"\nRESULT unsound, problems={len(problems)}")
        return 1

    operations = plan["operations"]
    print(f"[PASS] goal covered by {len(plan['criteria'])} criteria through {len(operations)} operations")
    for position, op in enumerate(operations, start=1):
        consumes = ", ".join(op.get("consumes") or []) or "request"
        print(f"       {position}. {op['id']}: {consumes} -> {op['produces']} "
              f"[{op.get('capability')}] verify: {op['verify']}")
    print("\nRESULT sound")
    return 0


if __name__ == "__main__":
    sys.exit(main())
