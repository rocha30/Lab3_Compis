from collections import defaultdict


def compute_first_of_sequence(symbols, first, non_terminals):
    result = set()
    for s in symbols:
        if s not in non_terminals:
            result.add(s)
            return result
        result |= first[s] - {'eps'}
        if 'eps' not in first[s]:
            return result
    result.add('eps')
    return result


def compute_follow(productions, non_terminals, first, start_symbol):
    follow = defaultdict(set)
    follow[start_symbol].add('$')

    changed = True
    while changed:
        changed = False

        for B in productions:
            for prod in productions[B]:
                for i, xi in enumerate(prod):
                    if xi not in non_terminals:
                        continue

                    beta = prod[i + 1:]

                    if not beta:
                        before = len(follow[xi])
                        follow[xi] |= follow[B]
                        if len(follow[xi]) > before:
                            changed = True
                    else:
                        first_beta = compute_first_of_sequence(beta, first, non_terminals)
                        before = len(follow[xi])
                        follow[xi] |= first_beta - {'eps'}
                        if len(follow[xi]) > before:
                            changed = True
                        if 'eps' in first_beta:
                            before = len(follow[xi])
                            follow[xi] |= follow[B]
                            if len(follow[xi]) > before:
                                changed = True

    return follow
