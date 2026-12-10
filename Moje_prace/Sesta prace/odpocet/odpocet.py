from time import sleep

try:
    sekundy = int(input("Zadej počet sekund: "))
except ValueError:
    print("Zadej celé číslo.")
else:
    if sekundy < 0:
        print("Počet sekund musí být alespoň 0.")
    else:
        # Záporný krok snižuje hodnotu a konečná nula se nevypisuje.
        for zbyva in range(sekundy, 0, -1):
            print(zbyva, flush=True)
            sleep(1)
        print("Čas vypršel.")
