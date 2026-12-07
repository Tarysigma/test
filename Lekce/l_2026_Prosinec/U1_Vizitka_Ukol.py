jmeno = input("Zadejte své jméno: ").strip()
prijmeni = input("Zadejte své příjmení: ").strip()
trida = input("Zadejte svou třídu: ").strip()

cele_jmeno_velke = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{login}@tria-tr.cz"
pocet_pismen = len(jmeno) + len(prijmeni)

cara = "=" * 40

print(cara)
print(f"{'ŠKOLNÍ VIZITKA':^40}")
print(cara)
print(f"{'Jméno a příjmení:':<22}{cele_jmeno_velke}")
print(f"{'Třída:':<22}{trida}")
print(f"{'Školní login:':<22}{login}")
print(f"{'Školní e-mail:':<22}{email}")
print(f"{'Počet písmen:':<22}{pocet_pismen}")
print(cara)