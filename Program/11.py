class TopDownParser:
    def __init__(self, grammar):
        self.grammar = grammar

    def parse(self, symbol, words):
        # If symbol is terminal
        if symbol not in self.grammar:
            if words and words[0] == symbol:
                return words[1:]
            else:
                return None

        # If symbol is non-terminal
        for production in self.grammar[symbol]:
            remaining = words
            for sym in production:
                remaining = self.parse(sym, remaining)
                if remaining is None:
                    break
            if remaining is not None:
                return remaining

        return None


# Grammar definition
grammar = {
    'S': [['NP', 'VP']],
    'NP': [['she'], ['he']],
    'VP': [['eats'], ['likes']]
}

parser = TopDownParser(grammar)

sentence = "she eats".split()

result = parser.parse('S', sentence)

if result == []:
    print("Accepted")
else:
    print("Rejected")
