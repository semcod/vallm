# ticket-025: Make the batch output module load on Python 3.11

- **Status**: IN_PROGRESS
- **Workflow state**: EDIT

SESSION_EXECUTION_AUTHORIZATION: on 2026-12-23 the user approved a pull request
that makes vallm work on Python 3.11 again.

`src/vallm/cli/output_formatters/batch.py` has an f-string whose expression spans
several lines. Only Python 3.12 and later can parse it, so on Python 3.11 every
import of `vallm.cli` and the `vallm` command itself fail with a SyntaxError.

AC-01: Every Python file in `src`, `tests` and `mcp` parses on Python 3.11.
AC-02: The printed batch output is the same as before on Python 3.13.
AC-03: The offline suite passes on Python 3.11 and 3.13.

No dependency, version or workflow changes. This ticket does not establish full
new-project adoption.
