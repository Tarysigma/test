# Generátor PIN kódu

## Cíl
Vygenerovat náhodný čtyřmístný PIN kód.

## Použití
Ve složce projektu spusť `python pin.py` a stiskni ENTER. Program vygeneruje náhodný PIN a zobrazí ho v terminálu.

## Technický popis
Skript používá modul `random` a funkci `random.randint(1000, 9999)` pro generování náhodného čísla. Funkce `input()` čeká na potvrzení uživatele a `print()` vypíše výsledný PIN. Program slouží pouze k procvičování Pythonu, nikoliv k zabezpečení účtů.