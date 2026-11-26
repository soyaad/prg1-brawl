import random

spelare_hp = 100
fiende_hp = 125

spelare_wins = 0
fiende_wins = 0
spelare_losses = 0
fiende_losses = 0

antal_spel = 0

Name = input("vad är ditt namn? :")

print(f"Hej {Name}, du har blivt utmanad av Grinchen för att du också vill själa julen men han vill vara den ÄNDA.")
print(" Du kommer spela totalt 20 rundor, efter alla rundor (tryck 2) där får du en ending")
print("lycka till!")

while True:
    print("\n1. Spela")
    print("2. Visa poäng")
    print("3. Avsluta")
    val = input("Välj: ")

    if val == "1":

        if antal_spel >= 20:
            print("Du har redan spelat 20 matcher. Du får inte spela fler >:(")
            continue

        spelare_hp = 100
        fiende_hp = 125

        while fiende_hp > 0 and spelare_hp > 0:
            spelar_skada = random.randint(10, 25)
            fiende_skada = random.randint(10, 20)

            fiende_hp -= spelar_skada
            print(f"{Name} attackerar Grinchen med polkagris som gör {spelar_skada}")
            print(f"Grinchens Hp {max(0, fiende_hp)}")

            if fiende_hp > 0:
                spelare_hp -= fiende_skada
                print(f"Grinchen attackerar {Name} med en ak-47 som gör {fiende_skada}")
                print(f"{Name} {max(0, spelare_hp)}")

        if spelare_hp > 0:
            print(f"{Name} slår Grinchen en sista gång innan han tillslut ger upp")
            print("Okej då!, du får själa julen.... du är värdig. - säger Grinchen")
            spelare_wins += 1
            fiende_losses += 1

        else:
            print(f"Grinchen sjuter {Name} en sista gång.")
            print("Jag sa ju att du inte var värdig - säger Grinchen")
            fiende_wins += 1
            spelare_losses += 1

        antal_spel += 1
        print(f"\nDu har spelat {antal_spel} av 20 matcher.")

    elif val == "2":
        print(f"{Name} har vunnit: {spelare_wins} gånger ")
        print(f"Grinchen har vunnit: {fiende_wins} gånger")

        if spelare_wins >= 10 and fiende_wins < 10:
            print(f"När {Name} har besegrat Grinchen hör de ett ljud av plingor")
            print(f"Ho ho ho, finns det några snälla barn? - säger Tomten")
            print(f"Tack for att du defeatade Grinchen! Du får nu bli min medhjälpare att dela ut presenter!")
            print("Good ending")

        elif fiende_wins >= 10 and spelare_wins < 10:
            print(f"När Grinchen har besegrat {Name} beger sig Grinchen till Vemdalen ")
            print(f"Grinchen kan enkelt själa julen då {Name} inte kan stoppa han")
            print("Bad ending")

        else: 
            print("ingen av er var tillräckligt bra så det blev ovangjort")
            print("Neutral ending")

    elif val == "3":
        print("Asså du kan ju inte bara ge upp, men okej.")
        break

    else:
        print("Ogiltigt val.")

print("Julkulet är  nu slut. ")




    

      
   




    



