class Earley:
    def __init__(self, grammar):
        self.G = grammar
        self.start = list(grammar.keys())[0]

    def parse(self, words):
        n = len(words)
        chart = [set() for _ in range(n + 1)]
        chart[0].add(('γ', self.start, 0, 0))

        for i in range(n + 1):
            changed = True
            while changed:
                changed = False
                for (lhs, rhs, dot, start) in list(chart[i]):

                    # If not complete
                    if dot < len(rhs):
                        sym = rhs[dot]

                        # Predictor
                        if sym in self.G:
                            for prod in self.G[sym]:
                                state = (sym, tuple(prod), 0, i)
                                if state not in chart[i]:
                                    chart[i].add(state)
                                    changed = True

                        # Scanner
                        elif i < n and sym == words[i]:
                            chart[i+1].add((lhs, rhs, dot+1, start))

                    # Completer
                    else:
                        for (plhs, prhs, pdot, pstart) in chart[start]:
                            if pdot < len(prhs) and prhs[pdot] == lhs:
                                state = (plhs, prhs, pdot+1, pstart)
                                if state not in chart[i]:
                                    chart[i].add(state)
                                    changed = True

        return ('γ', self.start, 1, 0) in chart[n]


# Example
grammar = {
    'S': [['NP', 'VP']],
    'NP': [['she'], ['he']],
    'VP': [['eats']]
}

parser = Earley(grammar)
print("Accepted" if parser.parse("she eats".split()) else "Rejected")
