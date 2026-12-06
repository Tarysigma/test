# Kvíz

## Cíl
Odpovědět na tři otázky a zjistit, kolik odpovědí bylo správně.

## Použití
Ve složce projektu spusť `python kviz.py`. U každé otázky zadej A, B nebo C. Program po každé odpovědi zobrazí správnou možnost a na konci vypíše skóre. Při zadání jiného znaku si vyžádá odpověď znovu.

## Technický popis
Seznam obsahuje trojice s otázkou, nabídkou možností a správným písmenem. Cyklus `for` prochází otázky a cyklus `while` kontroluje vstup. Metody `strip()` a `upper()` umožňují zadat i malé písmeno nebo písmeno obklopené mezerami. Za každou správnou odpověď program přičte jeden bod.
