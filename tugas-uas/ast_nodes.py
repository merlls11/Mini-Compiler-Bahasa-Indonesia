# Setiap class = satu jenis node di pohon sintaks (AST)

class Program:
    def __init__(self, statements):
        self.statements = statements

class Assign:
    """variabel x = 10"""
    def __init__(self, name, value):
        self.name  = name
        self.value = value

class Print:
    """cetak "halo" """
    def __init__(self, value):
        self.value = value

class BinOp:
    """x + y  atau  x > y"""
    def __init__(self, left, op, right):
        self.left  = left
        self.op    = op
        self.right = right

class Number:
    def __init__(self, value):
        self.value = float(value)

class String:
    def __init__(self, value):
        self.value = value[1:-1]  # buang tanda kutip

class Identifier:
    def __init__(self, name):
        self.name = name

class Boolean:
    def __init__(self, value):
        self.value = value == 'benar'

class IfStmt:
    """jika kondisi: ... lainnya: ..."""
    def __init__(self, condition, then_block, else_block=None):
        self.condition  = condition
        self.then_block = then_block
        self.else_block = else_block

class WhileStmt:
    """ketika kondisi: ..."""
    def __init__(self, condition, body):
        self.condition = condition
        self.body      = body