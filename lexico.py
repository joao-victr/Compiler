import re

class TokenType:
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER"
    INT = "INT"
    FLOAT = "FLOAT"
    LITER_STRING = "LITER_STRING"
    LITER_CHAR = "LITER_CHAR"
    OP_ASSIGNMENT = "OP_ASSIGNMENT"
    OP_RELATIONAL = "OP_RELATIONAL"
    OP_ARITHMETIC = "OP_ARITHMETIC"
    DELIMITER = "DELIMITER"


class Token:
    def __init__(self, type, value, line, column):
        self.type = type
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        return f"Token({self.type}, '{self.value}', line={self.line}, col={self.column})"

token_specs = [
    (re.compile(r'^\s+'), None),                     
    (re.compile(r'^//.*'), None),                   
    (re.compile(r'^/\*[\s\S]*?\*/'), None),          

    (re.compile(r'^\b(int|float|char|if|else|while|for|return|void)\b'), TokenType.KEYWORD),
    (re.compile(r'^[a-zA-Z_][a-zA-Z0-9_]*'), TokenType.IDENTIFIER),


    (re.compile(r'^(0|[1-9]\d*)\.\d+'), TokenType.FLOAT),
    (re.compile(r'^(0|[1-9]\d*)'), TokenType.INT),
    (re.compile(r'^"(?:[^"\\]|\\.)*"'), TokenType.LITER_STRING),
    (re.compile(r"^'(?:[^\\']|\\.)'"), TokenType.LITER_CHAR),
    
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
        raise Exception(
            f"Token invalido: '{string[0]}' na linha {self.line}, coluna {self.column}"
        )

    def forward(self, token):
        for char in token:
            if char == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1

        self.cursor += len(token)


if __name__ == "__main__":
    code = """
    int x = 10;
    float y = 3.14;
    char 1Iz = 'x';
    if (x >= 5) {
        x = x + 1;
    }
    """
    scanner = Scanner(code)
    while True:
        token = scanner.next_token()
        if token is None:
            break
        print(token)