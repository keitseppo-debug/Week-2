# Veejoomise kalkulaator
PÄEVANORM_ML = 2000
KLAAS_ML = 250

klaaside_arv = float(input("Mitu klaasi vett sa täna joonud oled? ").strip())
if klaaside_arv < 0:
    klaaside_arv = 0

joodud_ml = klaaside_arv * KLAAS_ML
protsent = (joodud_ml / PÄEVANORM_ML) * 100

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
