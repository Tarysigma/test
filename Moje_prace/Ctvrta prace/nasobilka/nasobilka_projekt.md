# Násobilka

## Cíl
Vypsat násobilku zadaného čísla a procvičit cyklus v Pythonu.

## Použití
Ve složce projektu spusť `python nasobilka.py` a zadej celé číslo. Pro číslo 7 program vypíše deset řádků od `7 × 1 = 7` po `7 × 10 = 70`. Při neplatném vstupu zobrazí chybovou zprávu.

## Technický popis
Skript používá vestavěné funkce Pythonu. Vstup převede pomocí `int()`. Cyklus `for` s `range(1, 11)` postupně vynásobí číslo hodnotami od 1 do 10. Chybný vstup ošetřuje výjimka `ValueError`.
