# ticket-027: Give batch validation the parser name of the language

- **Status**: IN_PROGRESS
- **Workflow state**: EDIT

SESSION_EXECUTION_AUTHORIZATION: on 2026-12-23 the user approved fixing
`vallm batch` and the 8 Ruff findings, and publishing release 0.1.97.

`src/vallm/cli/batch_process.py` passed `language.name` (for example `PYTHON`) to the
validators, which expect `tree_sitter_id` (`python`). No parser matched, so every file
got the verdict "review" and the command exited with code 2.

The same names also started the C and C++ include check, which could not be created and
stopped the whole command. `vallm validate` already had this error.

Import checks other than Python also reported a line number that was one too low.

AC-01: Batch validation passes a correct file and fails a broken one, for a language whose name differs from its parser too.
AC-02: `ruff check src/vallm tests/` reports no findings.
AC-03: The offline suite passes on Python 3.11 and 3.13.
AC-04: The version is 0.1.97 in every version file.

AC-05: Every language with an import check validates a correct file.

The formatting and mypy findings of the lint job are not part of this ticket.
