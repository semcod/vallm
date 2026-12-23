# ticket-026: Limit the grammar library to versions below 2

- **Status**: IN_PROGRESS
- **Workflow state**: EDIT

SESSION_EXECUTION_AUTHORIZATION: on 2026-12-23 the user approved limiting
`tree-sitter-language-pack`, updating its OneDev pins and publishing a release.

`tree-sitter-language-pack` 2.0.0 (2026-12-06) no longer has `get_parser`, which
`src/vallm/core/ast_compare.py` imports. The dependency had no upper limit, so a
fresh installation of vallm fails with an ImportError on `vallm validate`.

AC-01: A fresh installation of the built wheel validates a file on Python 3.11, 3.12 and 3.13.
AC-02: The locked package versions do not change.
AC-03: The offline suite passes on Python 3.11 and 3.13.

AC-04: The version is 0.1.96 in every version file, ready for publishing after the merge.

Support for version 2 of the library is not part of this ticket.
