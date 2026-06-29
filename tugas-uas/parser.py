from ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = [t for t in tokens if t.type != 'NEWLINE']
        self.pos    = 0

    def peek(self):
        return self.tokens[self.pos]

    def consume(self, expected_type=None):
        token = self.tokens[self.pos]
        if expected_type and token.type != expected_type:
            raise SyntaxError(
                f'[Parser] Ekspektasi {expected_type}, '
                f'dapet {token.type} ("{token.value}") di baris {token.line}'
            )
        self.pos += 1
        return token

    def parse(self):
        statements = []
        while self.peek().type != 'EOF':
            statements.append(self.parse_statement())
        return Program(statements)

    def parse_statement(self):
        tok = self.peek()

        if tok.type == 'VARIABEL':
            return self.parse_assign()
        elif tok.type == 'CETAK':
            return self.parse_print()
        elif tok.type == 'JIKA':
            return self.parse_if()
        elif tok.type == 'KETIKA':
            return self.parse_while()
        else:
            raise SyntaxError(
                f'[Parser] Statement tidak dikenal: "{tok.value}" di baris {tok.line}'
            )

    def parse_assign(self):
        self.consume('VARIABEL')
        name = self.consume('IDENT').value
        self.consume('ASSIGN')
        value = self.parse_expr()
        return Assign(name, value)

    def parse_print(self):
        self.consume('CETAK')
        value = self.parse_expr()
        return Print(value)

    def parse_if(self):
        self.consume('JIKA')
        condition = self.parse_expr()
        self.consume('COLON')
        then_block = self.parse_block()
        else_block = None
        if self.peek().type == 'LAINNYA':
            self.consume('LAINNYA')
            self.consume('COLON')
            else_block = self.parse_block()
        return IfStmt(condition, then_block, else_block)

    def parse_while(self):
        self.consume('KETIKA')
        condition = self.parse_expr()
        self.consume('COLON')
        body = self.parse_block()
        return WhileStmt(condition, body)

    def parse_block(self):
        statements = []
        while self.peek().type == 'INDENT':
            self.consume('INDENT')
            statements.append(self.parse_statement())
        return statements

    def parse_expr(self):
        left = self.parse_term()
        while self.peek().type == 'OP':
            op    = self.consume('OP').value
            right = self.parse_term()
            left  = BinOp(left, op, right)
        return left

    def parse_term(self):
        tok = self.peek()
        if tok.type == 'NUMBER':
            self.consume()
            return Number(tok.value)
        elif tok.type == 'STRING':
            self.consume()
            return String(tok.value)
        elif tok.type in ('BENAR', 'SALAH'):
            self.consume()
            return Boolean(tok.value)
        elif tok.type == 'IDENT':
            self.consume()
            return Identifier(tok.value)
        else:
            raise SyntaxError(
                f'[Parser] Nilai tidak valid: "{tok.value}" di baris {tok.line}'
            )