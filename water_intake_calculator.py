""" Arstid soovitavad juua päevas 2 liitrit vett.
Kirjuta programm, mis küsib kasutajalt, kui palju klaase vett ta juba joonud on. Oletame, et üks klaas = 250 ml.
Programm arvutab, mitu protsenti päevanormist on täidetud, ja annab tagasisidet:
Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“
Kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“
Kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“ """

#Alusta programmi.
#Küsi kasutajalt: "Mitu klaasitäit vett oled täna joonud? (üks klaas = 250ml)".
#Salvesta muutus kasutajasse glasses.
#Kui glasses on < 50, siis välasta ekraanile: „Joo rohkem vett, keha vajab seda!“
#Muidu, kui glasses on < 100, siis väljasta ekraanile: „Tubli, jätka samas vaimus!"
#Muidu, kui glasses on ≥ 100, siis väljasta ekraanile: „Suurepärane, oled oma päevase eesmärgi täitnud!“
#Lõpeta programm

goal = 2000
glasses = int(input("Mitu klaasitäit vett oled täna joonud? (üks klaas = 200ml)"))

percent = (glasses * 200 / goal) * 100
print(f"{percent}%")

if percent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")