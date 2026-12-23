"""C/C++ import validation."""

from typing import List, Dict, Any
from vallm.core.tree_sitter_compat import node_children, node_kind, node_start_row, node_text, parse_source, tree_root
from .base import BaseImportValidator


class CImportValidator(BaseImportValidator):
    """C/C++ import validator."""

    def __init__(self, language: str = "c"):
        self.language = language

    def get_language(self) -> str:
        """Get language identifier."""
        return self.language

    def _get_error_message(self, module_name: str) -> str:
        """Get error message for missing header."""
        return f"Header '{module_name}' not found"

    def _get_rule_name(self) -> str:
        """Get rule name for validation errors."""
        return "c.include.resolvable"

    def extract_imports(self, code: str) -> List[Dict[str, Any]]:
        """Extract #include <...> statements from C/C++ using tree-sitter.

        A header in quotes belongs to the project. Only the compiler options say where
        to look for it, so it is left out.
        """
        includes = []
        try:
            from vallm.core.ast_compare import _cached_get_parser

            parser = _cached_get_parser(self.language)
            tree = parse_source(parser, code)

            def walk(node):
                if node_kind(node) == "preproc_include":
                    for child in node_children(node):
                        if node_kind(child) == "system_lib_string":
                            header = node_text(child, code).strip("<>")
                            includes.append({"module": header, "line": node_start_row(node)})
                            break

                for child in node_children(node):
                    walk(child)

            walk(tree_root(tree))
        except Exception:
            pass

        return includes

    def module_exists(self, header_name: str) -> bool:
        """Check if a C/C++ header is known."""
        # Standard C headers
        c_headers = {
            "stdio.h",
            "stdlib.h",
            "string.h",
            "math.h",
            "ctype.h",
            "assert.h",
            "errno.h",
            "float.h",
            "limits.h",
            "locale.h",
            "setjmp.h",
            "signal.h",
            "stdarg.h",
            "stddef.h",
            "stdint.h",
            "stdio.h",
            "stdlib.h",
            "string.h",
            "time.h",
            "wchar.h",
            "wctype.h",
            "complex.h",
            "fenv.h",
            "inttypes.h",
            "stdatomic.h",
            "stdnoreturn.h",
            "threads.h",
            "uchar.h",
        }
        # Standard C++ headers (without .h)
        cpp_headers = {
            "iostream",
            "vector",
            "string",
            "map",
            "set",
            "algorithm",
            "memory",
            "utility",
            "functional",
            "iterator",
            "array",
            "deque",
            "forward_list",
            "list",
            "queue",
            "stack",
            "unordered_map",
            "unordered_set",
            "bitset",
            "regex",
            "thread",
            "mutex",
            "condition_variable",
            "future",
            "atomic",
            "chrono",
            "filesystem",
            "optional",
            "variant",
            "any",
            "span",
            "ranges",
            "concepts",
            "coroutine",
            "format",
        }
        if header_name in c_headers or header_name in cpp_headers:
            return True
        if header_name.endswith(".h") and header_name[:-2] in cpp_headers:
            return True
        return False


class CppImportValidator(CImportValidator):
    """C++ import validator."""

    def __init__(self, language: str = "cpp"):
        super().__init__(language)
