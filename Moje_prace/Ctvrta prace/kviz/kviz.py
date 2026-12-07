otazky = [
    ("Která planeta je nejblíž Slunci?", "A) Venuše   B) Merkur   C) Mars", "B"),
    ("Kolik stran má šestiúhelník?", "A) 5   B) 7   C) 6", "C"),
    ("Ve které zemi leží Řím?", "A) Itálie   B) Řecko   C) Španělsko", "A"),
]

skore = 0

for otazka, moznosti, spravna in otazky:
    print(otazka)
    print(moznosti)
    odpoved = input("Zadej A, B nebo C: ").strip().upper()

    # Při překlepu zůstaneme u stejné otázky.
    while odpoved not in ("A", "B", "C"):
        odpoved = input("Zkus znovu. Zadej A, B nebo C: ").strip().upper()

    if odpoved == spravna:
        skore += 1
        print(f"Správně, odpověď je {spravna}.")
    else:
        print(f"Správná odpověď je {spravna}.")
    print()

print(f"Skóre: {skore}/{len(otazky)}")
