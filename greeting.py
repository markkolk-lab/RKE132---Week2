#Alusta programmi
#Tervita kasutajat
#Küsi kasutajalt tema perekonnanime
#Palu kasutajal sisestada oma sugu (mees/naine)
#Kui kasutaja sisestas enda sooks "mees", siis programm väljastab „Tere, härra [Perekonnanimi]!“
#Kui kasutaja sisestas enda sooks "naine", siis programm väljastab „Tere, härra [Perekonnanimi]!“
#Kui kasutaja sisestas enda sooks midagi muud, siis programm väljastab „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“
#Programmi lõpp

print("Tere tulemast!")
last_name = input("Sisesta oma perekonnanimi:")
sex = input("Sisesta oma sugu (mees/naine):")

if sex == "mees":
    print("„Tere, härra" + " " + last_name + "!")
elif sex == "naine":
    print("Tere, proua" + " " + last_name + "!")
else:
    print("Tere tulemast," + last_name + "! (sugu ei ole oluline)")
exit
