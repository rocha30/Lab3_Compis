# Gramáticas de Prueba

## Gramática 1 — Expresiones Aritméticas
```
E  -> T E'
E' -> + T E' | eps
T  -> F T'
T' -> * F T' | eps
F  -> ( E ) | id
```

## Gramática 2 — Sentencias if/while
```
S  -> if E then S S' | while E do S | begin S L end | a
S' -> else S | eps
L  -> ; S L | eps
E  -> b
```

## Gramática 3 — Declaraciones y Asignaciones
```
P  -> D ; P | eps
D  -> int id | float id | id = E
E  -> T E'
E' -> + T E' | - T E' | eps
T  -> F T'
T' -> * F T' | / F T' | eps
F  -> ( E ) | id | num
```

## Gramática 4 — Listas y Bloques
```
B  -> { SL }
SL -> S SL | eps
S  -> id = E ; | if ( E ) B | while ( E ) B
E  -> E' EE
EE -> == E' EE | != E' EE | eps
E' -> T E''
E'' -> + T E'' | - T E'' | eps
T  -> id | num | ( E )
```

## Gramática 5 — Simple (para verificación manual rápida)
```
S -> A B
A -> a A | eps
B -> b B | b
```

## Gramática 6 — Derivaciones en cadena
```
A -> B C
B -> b | eps
C -> c | eps
```
