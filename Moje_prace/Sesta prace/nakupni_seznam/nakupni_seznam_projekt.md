# Nákupní seznam

## Cíl
Sestavit v terminálu očíslovaný seznam věcí k nákupu.

## Použití
Spusť `python nakupni_seznam.py` a zadávej položky po jedné. Každou potvrď Enterem. Prázdný řádek zadávání ukončí a program vypíše položky v pořadí, v jakém jsi je zadal. Po ukončení programu se seznam zahodí.

## Technický popis
Cyklus `while` načítá položky do seznamu pomocí `append()`. Metoda `strip()` odstraní mezery na okrajích vstupu, takže i samotné mezery ukončí zadávání. Funkce `enumerate()` přidá k položkám pořadová čísla od jedničky.
