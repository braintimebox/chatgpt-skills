import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from skillrun import SkillRunError, build_prompt, main, validate_response, load_skillrun_contract


TOKEN = "test-token"
CONTRACT = {
    "envelope": {"begin": "BEGIN", "end": "END"},
    "continuation_prefix": "  ",
    "sections": [
        {
            "heading": "Findings",
            "kind": "findings",
            "none_prefix": "NONE:",
            "none_requires_reason": True,
            "record_start": "Severity",
            "fields": [
                "Severity",
                "Location",
                "Evidence",
                "Root cause",
                "Recommended fix",
                "Verification",
            ],
            "severity_field": "Severity",
            "severity_values": ["Critical", "High", "Medium", "Low"],
        },
        {
            "heading": "Tests run",
            "kind": "records",
            "none_prefix": "NONE:",
            "none_requires_reason": True,
            "record_start": "Command",
            "fields": ["Command", "Result"],
        },
        {
            "heading": "Tests not run",
            "kind": "records",
            "none_value": "NONE",
            "record_start": "Not run",
            "fields": ["Not run", "Reason"],
        },
    ]
}


def response(findings=None, tests_run=None, tests_not_run="NONE", token=TOKEN):
    findings = findings or (
        "Severity: High\n"
        "Location: src/app.py:12\n"
        "Evidence: Reproduction returns an incorrect value\n"
        "Root cause: The branch skips input validation\n"
        "Recommended fix: Validate the input before dispatch\n"
        "Verification: Add a regression test and rerun the suite"
    )
    tests_run = tests_run or (
        "Command: python -m unittest discover -s tests -v\n"
        "Result: PASS, 18 tests"
    )
    return (
        f"BEGIN {token}\n"
        f"## Findings\n{findings}\n"
        f"## Tests run\n{tests_run}\n"
        f"## Tests not run\n{tests_not_run}\n"
        f"END {token}"
    )


class SkillRunContractTests(unittest.TestCase):
    def make_repo(self, *, skill=True, required=True, contract=True):
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        if skill:
            config = {
                "schema_version": 1,
                "required_files": ["audit_reference.md"],
                "response": CONTRACT,
            }
            skill_text = "# Code Audit\n## Workflow\nПроверь код."
            if contract is True:
                skill_text += (
                    "\n\n<!-- skillrun-contract:start -->\n"
                    + chr(96) * 3 + "json\n"
                    + json.dumps(config, ensure_ascii=False, indent=2)
                    + "\n" + chr(96) * 3 + "\n<!-- skillrun-contract:end -->\n"
                )
            elif contract == "invalid":
                skill_text += "\n<!-- skillrun-contract:start -->\n" + chr(96) * 3 + "json\n{bad json}\n" + chr(96) * 3 + "\n<!-- skillrun-contract:end -->"
            (root / "2001_SKILL_CODE_AUDIT.md").write_text(skill_text, encoding="utf-8")
        if required:
            (root / "audit_reference.md").write_text(
                "Обязательная ссылка.", encoding="utf-8"
            )
        registry = {
            "schema_version": 3,
            "modules": [
                {
                    "id": "2001",
                    "path": "2001_SKILL_CODE_AUDIT.md",
                    "name": "Code Audit",
                    "type": "skill",
                    "purpose": "Debug and audit existing code",
                    "dependencies": [],
                    "status": "active",
                    "module_version": "1.1.0",
                    "compatibility": {"status": "unverified"},
                }
            ],
        }
        (root / "MODULE_REGISTRY.json").write_text(
            json.dumps(registry, ensure_ascii=False), encoding="utf-8"
        )
        self.addCleanup(temp.cleanup)
        return root

    def contract(self, root):
        skill_text = (root / "2001_SKILL_CODE_AUDIT.md").read_text(encoding="utf-8")
        return load_skillrun_contract(skill_text)

    def test_build_prompt_includes_skill_task_reference_and_cyrillic(self):
        root = self.make_repo()
        prompt = build_prompt(root, "2001", "Проверь этот код", TOKEN)
        self.assertIn("# Code Audit", prompt)
        self.assertIn("Обязательная ссылка.", prompt)
        self.assertIn("Проверь этот код", prompt)
        self.assertIn(f"BEGIN {TOKEN}", prompt)
        self.assertIn(f"END {TOKEN}", prompt)
        self.assertIn("Tests not run", prompt)

    def test_build_rejects_unknown_route(self):
        root = self.make_repo()
        with self.assertRaises(SkillRunError):
            build_prompt(root, "9999", "Задача", TOKEN)

    def test_build_rejects_missing_skill_file(self):
        root = self.make_repo(skill=False)
        with self.assertRaises(SkillRunError):
            build_prompt(root, "2001", "Задача", TOKEN)

    def test_build_rejects_missing_required_file(self):
        root = self.make_repo(required=False)
        with self.assertRaises(SkillRunError):
            build_prompt(root, "2001", "Задача", TOKEN)

    def test_build_rejects_empty_task(self):
        root = self.make_repo()
        with self.assertRaises(SkillRunError):
            build_prompt(root, "2001", "  \n ", TOKEN)

    def test_build_failure_does_not_copy_prompt(self):
        root = self.make_repo(required=False)
        with patch("skillrun.copy_to_clipboard") as copy:
            result = main(["build", "2001", "--task", "Задача"], root=root)
        self.assertEqual(result, 2)
        copy.assert_not_called()

    def test_check_accepts_complete_contract(self):
        root = self.make_repo()
        route = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        self.assertEqual(validate_response(response(), TOKEN, contract), [])

    def test_check_rejects_wrong_token(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        errors = validate_response(response(token="wrong-token"), TOKEN, contract)
        self.assertTrue(any("BEGIN" in error or "END" in error or "token" in error.lower() for error in errors))

    def test_check_rejects_unexpected_heading_without_absorbing_its_content(self):
        root = self.make_repo()
        contract = self.contract(root)["response"]
        malformed = response().replace(
            "## Tests run",
            "## Unexpected\narbitrary text\n## Tests run",
        )
        errors = validate_response(malformed, TOKEN, contract)
        self.assertTrue(any("Unexpected section heading: ## Unexpected" in error for error in errors))

    def test_check_rejects_missing_section(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        text = response().replace("## Tests not run\nNONE\n", "")
        self.assertTrue(validate_response(text, TOKEN, contract))

    def test_check_rejects_missing_finding_field(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        text = response().replace("Evidence: Reproduction returns an incorrect value\n", "")
        errors = validate_response(text, TOKEN, contract)
        self.assertTrue(any("Evidence" in error for error in errors))

    def test_check_rejects_empty_finding_value(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        text = response().replace(
            "Evidence: Reproduction returns an incorrect value",
            "Evidence:   ",
        )
        errors = validate_response(text, TOKEN, contract)
        self.assertTrue(any("Evidence" in error and "empty" in error.lower() for error in errors))

    def test_check_rejects_findings_none_without_reason(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        errors = validate_response(response(findings="NONE:"), TOKEN, contract)
        self.assertTrue(errors)

    def test_check_rejects_tests_run_none_without_reason(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        errors = validate_response(response(tests_run="NONE:"), TOKEN, contract)
        self.assertTrue(errors)

    def test_check_rejects_invalid_severity(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        text = response().replace("Severity: High", "Severity: Urgent")
        errors = validate_response(text, TOKEN, contract)
        self.assertTrue(any("Severity" in error for error in errors))

    def test_check_rejects_response_with_only_empty_headings(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        text = (
            f"BEGIN {TOKEN}\n"
            "## Findings\n"
            "## Tests run\n"
            "## Tests not run\n"
            f"END {TOKEN}"
        )
        self.assertTrue(validate_response(text, TOKEN, contract))

    def test_check_rejects_tests_run_without_command(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        errors = validate_response(
            response(tests_run="Result: PASS"), TOKEN, contract
        )
        self.assertTrue(any("Command" in error for error in errors))

    def test_check_rejects_tests_not_run_without_reason(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        errors = validate_response(
            response(tests_not_run="Not run: Windows clipboard\nReason: "),
            TOKEN,
            contract,
        )
        self.assertTrue(any("Reason" in error for error in errors))

    def test_check_accepts_tests_not_run_none(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        self.assertEqual(
            validate_response(response(tests_not_run="NONE"), TOKEN, contract), []
        )


    def test_registry_contains_only_module_metadata_and_skillrun_contract_is_in_skill(self):
        registry = json.loads((ROOT / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        self.assertEqual(registry["schema_version"], 3)
        self.assertNotIn("skillrun", registry)
        self.assertTrue(all("route_when" not in item for item in registry["modules"]))
        contract = self.contract(ROOT)
        self.assertEqual(contract["schema_version"], 1)
        self.assertEqual(contract["required_files"], [])
        response_contract = contract["response"]
        self.assertEqual(
            [section["heading"] for section in response_contract["sections"]],
            ["Findings", "Tests run", "Tests not run"],
        )
        self.assertEqual(
            response_contract["sections"][0]["severity_values"],
            ["Critical", "High", "Medium", "Low"],
        )

    def rewrite_contract(self, root, mutate):
        skill_path = root / "2001_SKILL_CODE_AUDIT.md"
        skill_text = skill_path.read_text(encoding="utf-8")
        opening = chr(96) * 3 + "json\n"
        start = skill_text.index(opening) + len(opening)
        end = skill_text.index("\n" + chr(96) * 3, start)
        config = json.loads(skill_text[start:end])
        mutate(config)
        updated = json.dumps(config, ensure_ascii=False, indent=2)
        skill_path.write_text(skill_text[:start] + updated + skill_text[end:], encoding="utf-8")

    def test_loader_rejects_malformed_response_contract_schema(self):
        cases = [
            ("null fields", lambda c: c["response"]["sections"][0].update(fields=None)),
            ("wrong fields type", lambda c: c["response"]["sections"][0].update(fields="Severity")),
            ("duplicate fields", lambda c: c["response"]["sections"][0].update(fields=["Severity", "Severity"])),
            ("duplicate headings", lambda c: c["response"]["sections"][1].update(heading="Findings")),
            ("unsupported kind", lambda c: c["response"]["sections"][1].update(kind="unknown")),
            ("record start missing from fields", lambda c: c["response"]["sections"][1].update(record_start="Missing")),
            ("invalid severity values", lambda c: c["response"]["sections"][0].update(severity_values=None)),
            ("invalid envelope marker", lambda c: c["response"]["envelope"].update(begin=7)),
            ("invalid continuation prefix", lambda c: c["response"].update(continuation_prefix=None)),
            ("invalid NONE requirement", lambda c: c["response"]["sections"][0].update(none_requires_reason="yes")),
        ]
        for label, mutate in cases:
            with self.subTest(case=label):
                root = self.make_repo()
                self.rewrite_contract(root, mutate)
                with self.assertRaises(SkillRunError):
                    self.contract(root)

    def test_validate_response_returns_errors_for_malformed_contract(self):
        root = self.make_repo()
        contract = self.contract(root)["response"]
        contract["sections"][0]["fields"] = None
        errors = validate_response(response(), TOKEN, contract)
        self.assertTrue(errors)
        self.assertTrue(any("Response contract is invalid" in error for error in errors))

    def test_check_cli_reports_malformed_contract_without_traceback(self):
        root = self.make_repo()
        self.rewrite_contract(
            root,
            lambda c: c["response"]["sections"][0].update(fields=None),
        )
        response_file = root / "answer.txt"
        response_file.write_text(response(), encoding="utf-8")
        result = main(
            ["check", "2001", "--response", str(response_file), "--token", TOKEN],
            root=root,
        )
        self.assertEqual(result, 2)

    def test_build_rejects_missing_skillrun_contract(self):
        root = self.make_repo(contract=False)
        with self.assertRaises(SkillRunError):
            build_prompt(root, "2001", "Задача", TOKEN)

    def test_build_rejects_malformed_skillrun_contract(self):
        root = self.make_repo(contract="invalid")
        with self.assertRaises(SkillRunError):
            build_prompt(root, "2001", "Задача", TOKEN)


    def test_build_cli_copies_unicode_prompt_and_prints_one_time_token(self):
        with patch("skillrun.secrets.token_urlsafe", return_value=TOKEN):
            with patch("skillrun.copy_to_clipboard") as copy:
                result = main(
                    ["build", "2001", "--task", "Проверь этот код"],
                    root=ROOT,
                )
        self.assertEqual(result, 0)
        prompt = copy.call_args.args[0]
        self.assertIn("Проверь этот код", prompt)
        self.assertIn("# Code Audit", prompt)
        self.assertIn(f"BEGIN {TOKEN}", prompt)
        self.assertIn(f"END {TOKEN}", prompt)

    def test_check_cli_returns_nonzero_for_invalid_token(self):
        root = self.make_repo()
        response_file = root / "answer.txt"
        response_file.write_text(response(token="wrong-token"), encoding="utf-8")
        result = main(
            ["check", "2001", "--response", str(response_file), "--token", TOKEN],
            root=root,
        )
        self.assertEqual(result, 1)


    def test_findings_none_requires_reason_but_is_accepted_with_one(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        self.assertEqual(
            validate_response(
                response(findings="NONE: No files or changes were supplied to inspect."),
                TOKEN,
                contract,
            ),
            [],
        )

    def test_skillrun_uses_only_python_standard_library_imports(self):
        import ast

        tree = ast.parse((ROOT / "scripts/skillrun.py").read_text(encoding="utf-8"))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".", 1)[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".", 1)[0])
        self.assertLessEqual(
            imported,
            {"__future__", "argparse", "ctypes", "json", "os", "re", "secrets", "sys", "pathlib", "typing"},
        )

    def test_local_exception_is_documented_in_every_runtime_boundary_surface(self):
        for relative in [
            "1000_SYSTEM_CONFIG.md",
            "4000_WORKFLOWS.md",
            "CHATGPT_CUSTOM_INSTRUCTIONS.md",
            "GITHUB_RUNTIME.md",
            "README.md",
            "docs/ARCHITECTURE_REMINDER.md",
        ]:
            with self.subTest(path=relative):
                self.assertIn("scripts/skillrun.py", (ROOT / relative).read_text(encoding="utf-8"))

    def test_checker_disclaims_semantic_skill_execution(self):
        source = (ROOT / "scripts/skillrun.py").read_text(encoding="utf-8")
        self.assertIn("does not prove semantic execution of the Skill", source)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("does not prove that the audit was meaningfully performed", readme)


    def test_multiline_finding_values_are_supported(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        multiline = (
            "Severity: High\n"
            "Location: src/app.py:12\n"
            "Evidence: First observed symptom\n"
            "  Stack frame: handler()\n"
            "Root cause: Missing validation\n"
            "Recommended fix: Validate before dispatch\n"
            "Verification: Add regression test"
        )
        self.assertEqual(validate_response(response(findings=multiline), TOKEN, contract), [])


    def test_check_rejects_each_missing_finding_field(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        values = {
            "Severity": "High",
            "Location": "src/app.py:12",
            "Evidence": "Reproduction returns an incorrect value",
            "Root cause": "The branch skips input validation",
            "Recommended fix": "Validate the input before dispatch",
            "Verification": "Add a regression test and rerun the suite",
        }
        for field, value in values.items():
            with self.subTest(field=field):
                text = response().replace(f"{field}: {value}\n", "")
                errors = validate_response(text, TOKEN, contract)
                self.assertTrue(any(field in error for error in errors))

    def test_check_rejects_each_empty_finding_field(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        for field in CONTRACT["sections"][0]["fields"]:
            with self.subTest(field=field):
                text = response().replace(
                    f"{field}: " + {
                        "Severity": "High",
                        "Location": "src/app.py:12",
                        "Evidence": "Reproduction returns an incorrect value",
                        "Root cause": "The branch skips input validation",
                        "Recommended fix": "Validate the input before dispatch",
                        "Verification": "Add a regression test and rerun the suite",
                    }[field],
                    f"{field}:",
                )
                errors = validate_response(text, TOKEN, contract)
                self.assertTrue(any(field in error and "empty" in error.lower() for error in errors))

    def test_check_rejects_missing_and_empty_test_record_fields(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        for field in ["Command", "Result"]:
            with self.subTest(missing=field):
                test_run = (
                    "Result: PASS, 18 tests"
                    if field == "Command"
                    else "Command: python -m unittest discover -s tests -v"
                )
                errors = validate_response(response(tests_run=test_run), TOKEN, contract)
                self.assertTrue(any(field in error for error in errors))
            with self.subTest(empty=field):
                test_run = (
                    "Command:\nResult: PASS, 18 tests"
                    if field == "Command"
                    else "Command: python -m unittest discover -s tests -v\nResult:"
                )
                errors = validate_response(response(tests_run=test_run), TOKEN, contract)
                self.assertTrue(any(field in error and "empty" in error.lower() for error in errors))

    def test_check_rejects_missing_and_empty_skipped_test_fields(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        for field in ["Not run", "Reason"]:
            with self.subTest(missing=field):
                skipped = (
                    "Reason: Windows clipboard is not available in CI"
                    if field == "Not run"
                    else "Not run: Windows clipboard"
                )
                errors = validate_response(response(tests_not_run=skipped), TOKEN, contract)
                self.assertTrue(any(field in error for error in errors))
            with self.subTest(empty=field):
                skipped = (
                    "Not run:\nReason: Windows clipboard is not available in CI"
                    if field == "Not run"
                    else "Not run: Windows clipboard\nReason:"
                )
                errors = validate_response(response(tests_not_run=skipped), TOKEN, contract)
                self.assertTrue(any(field in error and "empty" in error.lower() for error in errors))

    def test_tests_not_run_none_does_not_accept_a_reason_suffix(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        errors = validate_response(
            response(tests_not_run="NONE: because"), TOKEN, contract
        )
        self.assertTrue(errors)

    def test_empty_task_cli_does_not_copy_prompt(self):
        with patch("skillrun.copy_to_clipboard") as copy:
            result = main(["build", "2001", "--task", "   "], root=ROOT)
        self.assertEqual(result, 2)
        copy.assert_not_called()

    def test_multiple_findings_are_validated_as_separate_records(self):
        root = self.make_repo()
        registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        contract = self.contract(root)["response"]
        two_findings = (
            "Severity: High\n"
            "Location: src/app.py:12\n"
            "Evidence: First defect\n"
            "Root cause: Missing validation\n"
            "Recommended fix: Validate input\n"
            "Verification: Add test A\n"
            "Severity: Low\n"
            "Location: src/utils.py:4\n"
            "Evidence: Second defect\n"
            "Root cause: Duplicate helper\n"
            "Recommended fix: Remove duplicate\n"
            "Verification: Add test B"
        )
        self.assertEqual(validate_response(response(findings=two_findings), TOKEN, contract), [])


if __name__ == "__main__":
    unittest.main()
