""" Kirjuta programm, mis küsib kasutajalt tema perekonnanime ja sugu (vali „m“ või „n“).
Programm tervitab kasutajat vastavalt soole:
Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“
Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“
Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“ """

#Alusta programmi.
#Küsi kasutajalt: "Mis on teie perekonnanimi?".
#Salvesta muutus kasutajasse name.
#Küsi kasutajalt: "Mis on teie sugu? (m/n)".
#Salvesta muutus kasutajasse sex.
#Kui sex on võrdne tähega "m", siis väljasta ekraanile: "Tere, härra [name]!"
#Muidu, kui sex on võrdne tähega "m", siis väljasta ekraanile: "Tere, proua [name]!"
#Muidu (kui sisestus ei olnud õige), siis väljasta ekraanile: "Tere tulemast, [name]! (sugu ei olegi tähtis)."
#Lõpeta programm


name = input("Mis on teie perekonnanimi?")
sex = input("Mis on teie sugu? (m/n)")

if sex == "m":
    print(f"Tere, härra {name}!")
elif sex == "n":
    print (f"Tere, proua {name}!")
else:
    print(f"Tere tulemast, {name}! (sugu ei olegi tähtis).")