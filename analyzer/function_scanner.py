import ast
import builtins

BUILTIN_FUNCTIONS = set(dir(builtins))


class FunctionAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.defined = set()
        self.called = set()
        self.imported = set()

    def visit_FunctionDef(self, node):
        if not node.name.startswith("_"):
            self.defined.add(node.name)
        self.generic_visit(node)

    def visit_Import(self, node):
        for alias in node.names:
            self.imported.add(alias.asname or alias.name)

    def visit_ImportFrom(self, node):
        for alias in node.names:
            self.imported.add(alias.asname or alias.name)

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            func_name = node.func.id
            if func_name not in BUILTIN_FUNCTIONS:
                self.called.add(func_name)

        elif isinstance(node.func, ast.Attribute):
            self.called.add(node.func.attr)

        self.generic_visit(node)


def analyze_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())

    analyzer = FunctionAnalyzer()
    analyzer.visit(tree)

    return analyzer.defined, analyzer.called | analyzer.imported
