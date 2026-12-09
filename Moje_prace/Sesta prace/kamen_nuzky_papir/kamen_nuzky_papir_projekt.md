# Kámen, nůžky, papír

## Cíl
Zahrát si jedno kolo proti počítači a procvičit podmínky v Pythonu.

## Použití
Ve složce projektu spusť `python kamen_nuzky_papir.py` a vyber `1` pro kámen, `2` pro nůžky nebo `3` pro papír. Program ukáže tah počítače a oznámí výhru, prohru nebo remízu. Při neplatné volbě zobrazí chybovou zprávu.

## Technický popis
Slovník spojuje čísla s názvy tahů. Funkce `random.choice()` náhodně vybere tah počítače. Další slovník určuje, který tah poráží který. Podmínky pak vyhodnotí kolo.
