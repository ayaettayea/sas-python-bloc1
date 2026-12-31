def factorialle(n):
    resultat=1
    for i in range(1,n+1):
        resultat =resultat*i
    return resultat
print(factorialle(5))
