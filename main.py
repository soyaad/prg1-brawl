

import random

spelare_hp = 100
fiende_hp = 125

spelare_wins = 0
fiende_wins = 0
spelare_losses = 0
fiende_losses = 0

antal_spel = 0

Name = input("vad är ditt namn? :")

print(f"Hej {Name}, du har blivit utmanad av Grinchen för att du också vill stjäla julen men han vill vara den ÄNDA.")
print("Du kommer spela totalt 20 rundor, efter alla rundor (tryck 2) där får du en ending")
print("lycka till!")

while True:

    while True:
        try:
            print("\n1. Spela")
            print("2. Visa poäng")
            print("3. Avsluta")

            val = int(input("Välj: "))

            if val in [1, 2, 3]:
                break
            else:
                print("Skriv 1, 2 eller 3.")

        except ValueError:
            print("Skriv 1, 2 eller 3.")

    if val == 1:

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
                print(f"Grinchen attackerar {Name} med en attack som gör {fiende_skada}")
                print(f"{Name} {max(0, spelare_hp)}")

        if spelare_hp > 0:
            print(f"{Name} slår Grinchen en sista gång innan han tillslut ger upp")
            print("Okej då!, du får stjäla julen.... du är värdig. - säger Grinchen")

            spelare_wins += 1
            fiende_losses += 1

        else:
            print(f"Grinchen besegrar {Name} en sista gång.")
            print("Jag sa ju att du inte var värdig - säger Grinchen")

            fiende_wins += 1
            spelare_losses += 1

        antal_spel += 1
        print(f"\nDu har spelat {antal_spel} av 20 matcher.")

    elif val == 2:

        print(f"{Name} har vunnit: {spelare_wins} gånger")
        print(f"Grinchen har vunnit: {fiende_wins} gånger")

        if antal_spel < 20:
            print(f"Du har spelat {antal_spel} av 20 matcher.")
            print(f"Du har {20 - antal_spel} matcher kvar.")

        else:
            if spelare_wins >= 10 and fiende_wins < 10:
                print(f"När {Name} har besegrat Grinchen hör de ett ljud av plingor")
                print("Ho ho ho, finns det några snälla barn? - säger Tomten")
                print("Tack för att du defeatade Grinchen! Du får nu bli min medhjälpare att dela ut presenter!")
                print("Good ending")

            elif fiende_wins >= 10 and spelare_wins < 10:
                print(f"När Grinchen har besegrat {Name} beger sig Grinchen till Vemdalen")
                print(f"Grinchen kan enkelt stjäla julen då {Name} inte kan stoppa honom")
                print("Bad ending")

            else:
                print("Ingen av er var tillräckligt bra så det blev oavgjort")
                print("Neutral ending")

    elif val == 3:
        print("Asså du kan ju inte bara ge upp, men okej.")
        break

print("Julkulet är nu slut.")
