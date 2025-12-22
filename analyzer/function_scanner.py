import ast

class FunctionAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.defined = set()
        self.called = set()

    def visit_FunctionDef(self, node):
        self.defined.add(node.name)
        self.generic_visit(node)

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            self.called.add(node.func.id)
        self.generic_visit(node)

def analyze_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())

    analyzer = FunctionAnalyzer()
    analyzer.visit(tree)
    return analyzer.defined, analyzer.called
