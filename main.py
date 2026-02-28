#Alusta programmi
#Küsi kasutajalt: "Mis päev on homme? (tööpäev/puhkepäev)".
#Salvesta muutujasse day.
#Kui day on võrdne sõnaga "tööpäev", siis väljastatakse ekraanile: "Ma lähen magama, head ööd."
#Kui day on võrdne sõnaga "puhkepäev", siis väljastatakse ekraanile: "Veel üks osa Netflixist."
#Muidu (kui sisend ei olnud õige), siis väljasta ekraanile: "Vale väärtus".
#Lõpeta programm.

""" day = input("Mis päev on homme? (tööpäev/puhkepäev):")
if day == "tööpäev":
    print("Ma lähen magama, head ööd.")
elif day == "puhkepäev":
    print("Veel üks osa Netflixist.")
else: 
    print ("Vale väärtus.") """

#Finantsnõustaja

""" print("Tere tulemast programmi 'Finantsnõustaja' !")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")

money = int (input("Kui palju raha sul preagu on?"))

if money < 2500:
    print("Sul ei ole Iphone'i jaoks piisavalt raha. Kogu raha edasi.")
elif money == 2500:
    print ("Sul on piisavalt raha, et osta Iphone.")
else: 
    print ("Saad osta Iphone 17 pro ja veel jääb raha üle.")
 """

#Sammulugeja
""" Sul oneesmärk teha iga päev 10 000 sammu, Programm küsib kasutajalt, mitu sammu ta on juba teinud, arvutab täitmise protsenti ja annab tagasisidet.
- Kui protsent < 50: "Alles poolel teel, ligu edasi!"
- Kui protsent < 75: "Tubli, oled peaaegu kohal!"
- Kui protsent >= 100: "Palju õnne, oled oma eesmärgi täitnud!"
 """
goal = 10000
steps = int(input("Mitu sammu oled juba teinud?:"))

percent = (steps/goal) * 100
print(f"{percent}%")

if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent < 75:
    print("Tubli, oled peaaegu kohal!")
elif percent < 100:
    print("Suurepärane, oled peaaegu kohal!")
else:
    print("Palju õnne, oled oma eesmärgi täitnud!")