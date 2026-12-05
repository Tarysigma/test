try:
    cislo = int(input("Zadej celé číslo: "))
except ValueError:
    print("Zadej platné celé číslo.")
else:
    # Horní mez range() se nepočítá, proto cyklus končí u desítky.
    for nasobitel in range(1, 11):
        print(f"{cislo} × {nasobitel} = {cislo * nasobitel}")
