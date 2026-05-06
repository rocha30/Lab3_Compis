from collections import defaultdict


def compute_first(productions, non_terminals):
    first = defaultdict(set)

    changed = True
    while changed:
        changed = False

        for A in productions:
            for prod in productions[A]:
                k = len(prod)
                i = 0
                while i < k:
                    xi = prod[i]

                    if xi == 'eps':
                        if 'eps' not in first[A]:
                            first[A].add('eps')
                            changed = True
                        break

                    if xi not in non_terminals:
                        if xi not in first[A]:
                            first[A].add(xi)
                            changed = True
                        break

                    before = len(first[A])
                    first[A] |= first[xi] - {'eps'}
                    if len(first[A]) > before:
                        changed = True

                    if 'eps' not in first[xi]:
                        break
                    i += 1

                else:
                    if 'eps' not in first[A]:
                        first[A].add('eps')
                        changed = True

    return first
