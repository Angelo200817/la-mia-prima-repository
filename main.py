contatore = 0
nome = input("Inserisci il tuo nome: ")
eta = int(input("Inserisci la tua età: "))
print("Il tuo nome è " + nome)
print("La tua età è " + str(eta))
if eta >= 18 :
    print("Sei maggiorenne")
else:
    print("Sei minorenne")
ripetizioni = int(input("Quante volte vuoi stampare il nome?"))
while contatore < ripetizioni :
    print(nome)
    contatore += 1