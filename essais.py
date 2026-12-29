number = float(input("please enter a number: "))

if number % 2 == 0 :
    print(f"{number} is even")
else :
    print(f"{number} is odd")

note = int(input("veullez entrer votre note: "))

if note >= 10 and note < 14 :
    print("passable")
elif note >= 14 : 
    print("bien")
elif note > 20 or note < 0 :
    print("impossible")
else : 
    print("non admis")        
