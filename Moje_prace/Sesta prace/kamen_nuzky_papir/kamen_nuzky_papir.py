import random

tahy = {"1": "kámen", "2": "nůžky", "3": "papír"}
vyherni_tahy = {"1": "2", "2": "3", "3": "1"}

hrac = input("Vyber 1 (kámen), 2 (nůžky) nebo 3 (papír): ").strip()

if hrac not in tahy:
    print("Neplatná volba.")
else:
    pocitac = random.choice(list(tahy))
    print(f"Ty: {tahy[hrac]}, počítač: {tahy[pocitac]}")

    if hrac == pocitac:
        print("Remíza.")
    # Slovník říká, který tah počítače hráč svým tahem porazí.
    elif vyherni_tahy[hrac] == pocitac:
        print("Výhra.")
    else:
        print("Prohra.")
