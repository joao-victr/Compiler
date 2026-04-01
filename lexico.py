import re

class TokenType:
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER"
    INT = "INT"
    FLOAT = "FLOAT"
    LITERAL_STRING = "LITERAL_STRING"
    LITERAL_CHAR = "LITERAL_CHAR"
    OP_ASSIGNMENT = "OP_ASSIGNMENT"
    OP_RELATIONAL = "OP_RELATIONAL"
    OP_ARITHMETIC = "OP_ARITHMETIC"
    DELIMITER = "DELIMITER"
    ERROR = "ERROR"

class Token:
    def __init__(self, type, value, line, column):
        self.type = type
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        return f"{self.type}, '{self.value}', linha={self.line}, coluna={self.column}"

token_specs = [
    (re.compile(r'^\s+'), None),                     
    (re.compile(r'^//.*'), None),                   
    (re.compile(r'^/\*[\s\S]*?\*/'), None),          
    (re.compile(r'^\b(int|float|char|if|else|while|for|return|void)\b'), TokenType.KEYWORD),
    (re.compile(r'^[a-zA-Z_][a-zA-Z0-9_]*'), TokenType.IDENTIFIER),
    (re.compile(r'^(0|[1-9]\d*)\.\d+'), TokenType.FLOAT),
    (re.compile(r'^(0|[1-9]\d*)'), TokenType.INT),
    (re.compile(r'^"(?:[^"\\]|\\.)*"'), TokenType.LITERAL_STRING),
    (re.compile(r"^'(?:[^\\']|\\.)'"), TokenType.LITERAL_CHAR),
    (re.compile(r'^(==|!=|<=|>=|<|>)'), TokenType.OP_RELATIONAL),
    (re.compile(r'^='), TokenType.OP_ASSIGNMENT),
    (re.compile(r'^(\+|-|\*|/)'), TokenType.OP_ARITHMETIC),
    (re.compile(r'^(\(|\)|\{|\}|\[|\]|;|,)'), TokenType.DELIMITER),
]


class Scanner:
    def __init__(self, input_text):
        self.input = input_text
        self.cursor = 0
        self.line = 1
        self.column = 1

    def next_token(self):
        if self.cursor >= len(self.input):
            return None

        string = self.input[self.cursor:]

        for regex, token_type in token_specs:
            match = regex.match(string)
            if match:
                token = match.group(0)
                token_line = self.line
                token_column = self.column
                self.forward(token)
                if token_type is None:
                    return self.next_token()

                return Token(token_type, token, token_line, token_column)
        error_char = string[0]
        token_line = self.line
        token_column = self.column
        self.forward(error_char)
        return Token(TokenType.ERROR, error_char, token_line, token_column)

    def forward(self, token):
        for char in token:
            if char == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1
        self.cursor += len(token)

if __name__ == "__main__":
    with open("main.c", "r", encoding="utf-8") as f:
        code = f.read()
        
    scanner = Scanner(code)
    while True:
        token = scanner.next_token()
        if token is None:
            break
        print(token)