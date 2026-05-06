from grammar import parse_grammar
from first import compute_first
from follow import compute_follow
from display import mostrar_resultados


def main():
    print("Calculador de FIRST y FOLLOW")
    print("Ingresa las producciones de la gramática.")
    print("Usa '|' para alternativas y 'eps' para ε.")
    print("Escribe 'fin' cuando termines.\n")

    lines = []
    while True:
        line = input("> ")
        if line.strip() == 'fin':
            break
        if line.strip():
            lines.append(line)

    if not lines:
        print("No se ingresaron producciones.")
        return

    productions, non_terminals, terminals, start = parse_grammar(lines)
    first = compute_first(productions, non_terminals)
    follow = compute_follow(productions, non_terminals, first, start)
    mostrar_resultados(non_terminals, terminals, first, follow)


if __name__ == '__main__':
    main()
