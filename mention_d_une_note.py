note = float(input("note sure 20: "))

if note > 20 or note < 0 :
    print("note est invalide")
elif note >= 16  :
    print("tres bien")
elif note >= 14 :
    print("bien")
elif note >= 12 :
    print("assez bien")
elif note >= 10 :
    print("passable")
else :
    print("non admis")         
