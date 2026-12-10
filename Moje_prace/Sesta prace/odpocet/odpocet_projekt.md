# Odpočet

## Cíl
Odpočítat zadaný počet sekund a oznámit konec.

## Použití
Ve složce projektu spusť `python odpocet.py` a zadej celé nezáporné číslo. Pro hodnotu `3` program vypíše 3, 2 a 1 v sekundových intervalech. Potom vypíše „Čas vypršel.“ Hodnota 0 ukončí odpočet hned.

## Technický popis
Skript převede vstup pomocí `int()` a odmítne záporná čísla i neplatný formát. Cyklus `for` prochází hodnoty od zadaného čísla po jedničku. Funkce `sleep(1)` ze standardního modulu `time` po každém výpisu počká jednu sekundu.
