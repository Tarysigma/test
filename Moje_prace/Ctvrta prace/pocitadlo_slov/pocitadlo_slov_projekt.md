# Počítadlo slov

## Cíl
Zjistit, kolik slov obsahuje zadaný řádek textu.

## Použití
Ve složce projektu spusť `python pocitadlo_slov.py`. Napiš text a stiskni Enter. Při zadání `Dnes píšu v Pythonu` program vypíše `Počet slov: 4`. Prázdný vstup vrátí nulu.

## Technický popis
Metoda `split()` rozdělí text podle bílých znaků. Několik mezer za sebou nevytvoří prázdné položky. Funkce `len()` spočítá položky seznamu. Interpunkce připojená ke slovu zůstává jeho součástí.
