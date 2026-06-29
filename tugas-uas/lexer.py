import re

# Semua jenis token yang dikenali
TOKEN_TYPES = [
    ('NUMBER',    r'\d+(\.\d+)?'),
    ('STRING',    r'"[^"]*"'),
    ('VARIABEL',  r'\bvariabel\b'),
    ('CETAK',     r'\bcetak\b'),
    ('JIKA',      r'\bjika\b'),
    ('LAINNYA',   r'\blainnya\b'),
    ('KETIKA',    r'\bketika\b'),
    ('BENAR',     r'\bbenar\b'),
    ('SALAH',     r'\bsalah\b'),
    ('IDENT',     r'[a-zA-Z_]\w*'),
    ('OP',        r'==|!=|>=|<=|>|<|\+|-|\*|/'),
    ('ASSIGN',    r'='),
    ('COLON',     r':'),
    ('NEWLINE',   r'\n'),
    ('INDENT',    r'    '),           # 4 spasi
    ('SKIP',      r'[ \t]+'),         # spasi/tab diabaikan
    ('COMMENT',   r'#[^\n]*'),        # komentar diabaikan
]

class Token:
    def __init__(self, type_, value, line):
        self.type  = type_
        self.value = value
        self.line  = line

    def __repr__(self):
        return f'Token({self.type}, {repr(self.value)}, line={self.line})'


class Lexer:
    def __init__(self, source):
        self.source = source
        self.tokens = []

    def tokenize(self):
        source = self.source
        line   = 1
        pos    = 0

        while pos < len(source):
            match = None
            for token_type, pattern in TOKEN_TYPES:
                regex = re.compile(pattern)
                match = regex.match(source, pos)
                if match:
                    value = match.group(0)
                    if token_type == 'NEWLINE':
                        line += 1
                        self.tokens.append(Token('NEWLINE', value, line))
                    elif token_type not in ('SKIP', 'COMMENT'):
                        self.tokens.append(Token(token_type, value, line))
                    pos = match.end()
                    break

            if not match:
                raise SyntaxError(
                    f'[Lexer] Karakter tidak dikenal: {repr(source[pos])} di baris {line}'
                )

        self.tokens.append(Token('EOF', '', line))
        return self.tokens