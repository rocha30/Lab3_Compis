def mostrar_resultados(non_terminals, terminals, first, follow):
    print("\n=== SÍMBOLOS ===")
    print("No terminales:", non_terminals)
    print("Terminales:   ", terminals)

    print("\n=== FIRST ===")
    for nt in non_terminals:
        print(f"  FIRST({nt}) = {{ {', '.join(sorted(first[nt]))} }}")

    print("\n=== FOLLOW ===")
    for nt in non_terminals:
        print(f"  FOLLOW({nt}) = {{ {', '.join(sorted(follow[nt]))} }}")
