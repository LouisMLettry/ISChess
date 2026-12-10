# Analyse - évaluation

Ici on regroupe les petits tests qu'on a fait pour rendre l'évaluation plus rapide.

## Comment on mesure

On appelle `evaluate` 10 000 fois sur le plateau de départ et on divise le temps total par 10 000.

```python
import time
t = time.perf_counter()
for _ in range(10000):
    evaluate(board, "0w0")
print((time.perf_counter() - t) / 10000 * 1e6, "µs par appel")
```

## Test 1 : check si la case est vide

On sait pas quelle façon est la plus rapide pour savoir si une case est vide, donc on a testé les 3:

| Code | Temps |
|---|---|
| `if not square` | 6.1 ns |
| `square == ''` | 9.1 ns |
| `len(square) == 0` | 11.3 ns |

