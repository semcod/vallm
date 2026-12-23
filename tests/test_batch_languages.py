import json

import pytest
from typer.testing import CliRunner

from vallm.cli import app


@pytest.mark.parametrize(
    ("name", "good", "broken"),
    [
        ("module.py", "def add(a, b):\n    return a + b\n", "def add(a, b:\n    return\n"),
        # The language is called H and ZSH here, but the parsers are "c" and "bash".
        ("header.h", "#include <stdio.h>\nint add(int a, int b);\n", "int add(int a, {{{\n"),
        ("script.zsh", "echo hello\n", "if then fi (((\n"),
        # The other languages with an import check.
        ("main.c", '#include "own.h"\nint main(void) { return 0; }\n', "int main( {{{\n"),
        ("main.cpp", "#include <vector>\nstd::vector<int> v;\n", "int main( {{{\n"),
        (
            "main.go",
            'package main\n\nimport "fmt"\n\nfunc main() { fmt.Println(1) }\n',
            "func ((\n",
        ),
        ("main.rs", "use std::fs;\nfn main() {}\n", "fn main( {{{\n"),
        ("Main.java", "import java.util.List;\nclass Main {}\n", "class {{{ (\n"),
        ("main.js", 'const fs = require("fs");\n', "function ( {{{\n"),
        ("main.ts", "const a: number = 1;\n", "function ( {{{\n"),
    ],
)
def test_batch_uses_the_parser_of_the_detected_language(tmp_path, name, good, broken):
    def run(code):
        (tmp_path / name).write_text(code)
        result = CliRunner().invoke(
            app, ["batch", str(tmp_path), "--recursive", "--format", "json"]
        )
        report = json.loads(result.stdout[result.stdout.index("{") :])
        return result.exit_code, report["summary"]["passed"], report["files"][0]

    exit_code, passed, file = run(good)
    assert (exit_code, passed, file["verdict"], file["issues"]) == (0, 1, "pass", [])

    exit_code, passed, file = run(broken)
    assert (exit_code, passed, file["verdict"]) == (2, 0, "fail")
    assert file["issues"][0]["rule"] in {"syntax.parse", "syntax.tree_sitter"}


def test_unknown_system_header_is_reported(tmp_path):
    (tmp_path / "main.cpp").write_text("#include <vector>\n#include <no_such_header>\n")
    result = CliRunner().invoke(app, ["batch", str(tmp_path), "--recursive", "--format", "json"])
    report = json.loads(result.stdout[result.stdout.index("{") :])
    (issue,) = report["files"][0]["issues"]
    assert (issue["rule"], issue["line"]) == ("c.include.resolvable", 2)
