#Alusta programmi
#Tervita kasutajat
#Kirjelda kasutajale arstide soovitus vee joomise päevase normi osas.
#Küsi kasutajalt, mitu klaasi vett on ta joonud.
#Programm võtab 1 klaasi mahuks 250 ja päevase norm koguseks 2000
#Programm arvutab päevase vee normi protsendi valemiga ((klaas * 250)/veenorm)*100)
#Kui protsent on väiksem kui 50, „Joo rohkem vett, keha vajab seda!“
#Kui protsent on väiksem kui 100, siis programm väljastab „Tubli, jätka samas vaimus!“
#Kui protsent on suurem või võrdne 100, siis programm väljastab „Suurepärane, oled oma päevase eesmärgi täitnud!“
#Programmi lõpp


print("Tere")
print("Arstid soovitavad juua päevas 2 liitrit vett, mis on umbes 8 klaasi vett.")
print("Kui palju oled sina vett joonud?")

water = 2000
glass = int(input("Mitu klaasi vett oled sa joonud?:"))

percent = (((glass * 250)/water)*100)
print(f"{percent}%")

if percent < 50:
    print("„Joo rohkem vett, keha vajab seda!“")
elif percent < 100: 
    print("„Tubli, jätka samas vaimus!“")
elif percent >= 100:
    print("„Suurepärane, oled oma päevase eesmärgi täitnud!“")
exit

