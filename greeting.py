# Programm "Tervitus"
perekonnanimi = input("Sisesta oma perekonnanimi: ").strip()
sugu = input("Vali sugu (m või n): ").strip().lower()

if sugu == "m":
    print(f"Tere, härra {perekonnanimi}!")
elif sugu == "n":
    print(f"Tere, proua {perekonnanimi}!")
else:
    print(f"Tere tulemast, {perekonnanimi}! (sugu ei olegi tähtis).")
