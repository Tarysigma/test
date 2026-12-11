polozky = []
polozka = input("Položka (prázdný řádek ukončí zadávání): ").strip()

# Prázdný vstup slouží jako pokyn k výpisu seznamu.
while polozka:
    polozky.append(polozka)
    polozka = input("Další položka: ").strip()

if polozky:
    print("Nákupní seznam")
    for cislo, polozka in enumerate(polozky, start=1):
        print(f"{cislo}. {polozka}")
else:
    print("Seznam je prázdný.")
