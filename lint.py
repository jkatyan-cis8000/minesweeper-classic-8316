#!/usr/bin/env python3
"""
Linter for Minesweeper source code.
Enforces layer architecture, import rules, and line limits.
"""

import ast
import os
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Define layer ordering for import validation
LAYER_ORDER = ["utils", "providers", "types", "config", "repo", "service", "runtime", "ui"]

# Valid imports per layer (layers that may be imported from)
LAYER_IMPORTS = {
    "types": {"types"},
    "config": {"types", "config"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
    "providers": {"types", "config", "utils", "providers"},
    "utils": {"utils"},
}

# Max lines per file
MAX_LINES = 300

# Layer directories
LAYERS = set(LAYER_ORDER)


def get_layer(filepath: str) -> str:
    """Determine which layer a file belongs to."""
    rel_path = Path(filepath)
    parts = rel_path.parts
    if len(parts) < 2:
        return ""
    # First directory after src/ is the layer
    if parts[0] == "src" and len(parts) >= 2:
        layer = parts[1]
        if layer in LAYERS:
            return layer
    return ""


def get_allowed_imports(layer: str) -> Set[str]:
    """Get set of allowed import layers for a given layer."""
    return LAYER_IMPORTS.get(layer, set())


def parse_imports(filepath: str) -> List[Tuple[str, int]]:
    """
    Parse import statements from a Python file.
    Returns list of (imported_module, line_number).
    """
    imports = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            source = f.read()
        tree = ast.parse(source, filename=filepath)
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    # Get top-level module
                    module_name = alias.name.split(".")[0]
                    imports.append((module_name, node.lineno))
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    module_name = node.module.split(".")[0]
                    imports.append((module_name, node.lineno))
    except SyntaxError:
        pass
    return imports


def get_import_layer(module_name: str) -> str:
    """Determine which layer a module import refers to."""
    # Check if it's a standard library import
    std_lib_modules = {"os", "sys", "math", "random", "typing", "enum", "dataclasses", "json", "pathlib"}
    if module_name in std_lib_modules:
        return "stdlib"
    
    # Check if it's a third-party import
    third_party = {"rich"}
    if module_name in third_party:
        return "third_party"
    
    # Could be a local import - check if it matches our layers
    if module_name in LAYERS:
        return module_name
    
    # Could be a sub-module of a layer (e.g., "service.game")
    for layer in LAYERS:
        if module_name == layer or module_name.startswith(layer + "."):
            return layer
    
    return "unknown"


def lint_file(filepath: str) -> List[str]:
    """Lint a single file and return list of violations."""
    violations = []
    rel_path = Path(filepath)
    
    # Check file is in src/
    if not str(rel_path).startswith("src/"):
        violations.append(f"{filepath}: File must be under src/ directory")
        return violations
    
    layer = get_layer(filepath)
    if not layer:
        violations.append(f"{filepath}: File not in a valid layer directory")
        return violations
    
    # Check line count
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
        if len(lines) > MAX_LINES:
            violations.append(f"{filepath}: File exceeds {MAX_LINES} lines ({len(lines)} lines)")
    except IOError:
        violations.append(f"{filepath}: Could not read file")
        return violations
    
    # Check imports
    imports = parse_imports(filepath)
    allowed = get_allowed_imports(layer)
    
    for module_name, line_num in imports:
        import_layer = get_import_layer(module_name)
        
        if import_layer == "stdlib":
            # Standard library is always allowed
            continue
        elif import_layer == "third_party":
            # Third-party imports need to be in providers or utils
            if layer not in ("providers", "utils"):
                violations.append(
                    f"{filepath}:{line_num}: Third-party import '{module_name}' not allowed in layer '{layer}'"
                )
        elif import_layer == "unknown":
            violations.append(
                f"{filepath}:{line_num}: Unknown module '{module_name}' import"
            )
        elif import_layer not in allowed:
            violations.append(
                f"{filepath}:{line_num}: Import from '{import_layer}' not allowed in layer '{layer}'"
            )
    
    return violations


def lint_all() -> Tuple[List[str], int]:
    """Lint all Python files in src/ and return violations."""
    all_violations = []
    src_dir = Path("src")
    
    if not src_dir.exists():
        return all_violations, 0
    
    for filepath in src_dir.rglob("*.py"):
        violations = lint_file(str(filepath))
        all_violations.extend(violations)
    
    return all_violations, len(all_violations)


def main():
    """Main entry point."""
    violations, count = lint_all()
    
    if count == 0:
        print("All files pass linting.")
        sys.exit(0)
    else:
        print(f"Found {count} linting violation(s):\n")
        for v in violations:
            print(v)
        sys.exit(1)


if __name__ == "__main__":
    main()
