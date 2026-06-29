from ast_nodes import *

class CodeGenerator:
    def __init__(self):
        self.output = []
        self.indent = 0

    def emit(self, line):
        self.output.append('    ' * self.indent + line)

    def generate(self, node):
        method = f'gen_{type(node).__name__}'
        generator = getattr(self, method)
        return generator(node)

    def gen_Program(self, node):
        for stmt in node.statements:
            self.generate(stmt)
        return '\n'.join(self.output)

    def gen_Assign(self, node):
        value = self.generate(node.value)
        self.emit(f'{node.name} = {value}')

    def gen_Print(self, node):
        value = self.generate(node.value)
        self.emit(f'print({value})')

    def gen_BinOp(self, node):
        left  = self.generate(node.left)
        right = self.generate(node.right)
        return f'({left} {node.op} {right})'

    def gen_Number(self, node):
        val = node.value
        return str(int(val)) if val == int(val) else str(val)

    def gen_String(self, node):
        return f'"{node.value}"'

    def gen_Boolean(self, node):
        return 'True' if node.value else 'False'

    def gen_Identifier(self, node):
        return node.name

    def gen_IfStmt(self, node):
        condition = self.generate(node.condition)
        self.emit(f'if {condition}:')
        self.indent += 1
        for stmt in node.then_block:
            self.generate(stmt)
        self.indent -= 1
        if node.else_block:
            self.emit('else:')
            self.indent += 1
            for stmt in node.else_block:
                self.generate(stmt)
            self.indent -= 1

    def gen_WhileStmt(self, node):
        condition = self.generate(node.condition)
        self.emit(f'while {condition}:')
        self.indent += 1
        for stmt in node.body:
            self.generate(stmt)
        self.indent -= 1