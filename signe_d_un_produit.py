x = float(input("x: "))
y = float(input("y: "))

if x > 0 and  y > 0 or x < 0 and y < 0 :
    print("le produit est positif")

elif x > 0 and y < 0 or x < 0 and y > 0 :
    print("le produit est negatif")

else :
    print("le produit es nul")
