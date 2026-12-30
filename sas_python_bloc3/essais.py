total=0
for i in range(1,4):
    total=total+i
    print(total)


# Exemple while sans n = n + 1 -> boucle infinie (à arrêter avec Ctrl + C).
# Pourquoi : n reste toujours <= 3, donc la condition reste True et le programme ne sort jamais.
# Pour le daily : "Sans n = n + 1, la boucle while devient infinie ; on l'arrête avec Ctrl + C

# continue/break 
for i in range(1,8):
    if i == 4:
         continue
    if i==8:
         break
    print(i)


while True:
     mot=input("tape un mot :")
     if mot =="stop":
           break
print (" tu as écrit :",mot)



