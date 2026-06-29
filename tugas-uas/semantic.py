from ast_nodes import *

class SemanticAnalyzer:
    def __init__(self):
        self.variables = {}

    def analyze(self, node):
        method = f'analyze_{type(node).__name__}'
        analyzer = getattr(self, method, self.generic)
        return analyzer(node)

    def generic(self, node):
        pass

    def analyze_Program(self, node):
        for stmt in node.statements:
            self.analyze(stmt)

    def analyze_Assign(self, node):
        self.analyze(node.value)
        self.variables[node.name] = True
        print(f'    [Semantic] Variabel "{node.name}" dideklarasi ✓')

    def analyze_Print(self, node):
        self.analyze(node.value)

    def analyze_Identifier(self, node):
        if node.name not in self.variables:
            raise NameError(
                f'[Semantic] Variabel "{node.name}" belum dideklarasi!'
            )

    def analyze_BinOp(self, node):
        self.analyze(node.left)
        self.analyze(node.right)

    def analyze_IfStmt(self, node):
        self.analyze(node.condition)
        for stmt in node.then_block:
            self.analyze(stmt)
        if node.else_block:
            for stmt in node.else_block:
                self.analyze(stmt)

    def analyze_WhileStmt(self, node):
        self.analyze(node.condition)
        for stmt in node.body:
            self.analyze(stmt)

    def analyze_Number(self, node):  pass
    def analyze_String(self, node):  pass
    def analyze_Boolean(self, node): pass