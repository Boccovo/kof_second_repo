no=input("Que veux-tu faire ?\na pour addition\ns pour soustration\nm pour multiplication\nd pour division ")
if no=="a":
     print("Donne les nombres que tu veux additionner")
     x=int(input(" "))
     y=int(input(" "))
     print("La somme des deux nombres est : ", x + y)
if no=="s":
     print("Donne les deux nombres ")
     x=int(input(" "))
     y=int(input(" "))
     print("Le reste de la soustraction de y de x est :",x-y)
if no=="m":
     print("donne les nombres que tu veux multiplier")
     x=int(input(" "))
     y=int(input(" "))
     print("le produit des deux nombres est:",x*y)
if no=="d":
     print("donne les deux nombres")
     x=int(input(" "))
     y=int(input(" "))
     print("le quotien est :",x/y)
     print("Au revoir")
input()

