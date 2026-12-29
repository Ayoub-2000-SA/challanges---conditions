prix = float(input("entrer le prix: "))
heure = int(input("entrer l'heure: "))

if heure > 23 or heure < 0 or prix < 0 :
    print("erreur veullez reesayer")

elif heure >= 20 or heure <= 6 :
    print(prix+(prix*1/2))

else :
    print(prix)

