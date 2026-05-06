from collections import defaultdict


def parse_grammar(lines):
    productions = defaultdict(list)
    non_terminals = []
    start_symbol = None

    for line in lines:
        if '->' not in line:
            continue
        lhs, rhs = line.split('->', 1)
        lhs = lhs.strip()

        if start_symbol is None:
            start_symbol = lhs
        if lhs not in non_terminals:
            non_terminals.append(lhs)

        for alt in rhs.split('|'):
            symbols = alt.strip().split()
            productions[lhs].append(symbols)

    terminals = set()
    for nt in non_terminals:
        for prod in productions[nt]:
            for sym in prod:
                if sym not in non_terminals and sym != 'eps':
                    terminals.add(sym)

    return productions, non_terminals, sorted(terminals), start_symbol
