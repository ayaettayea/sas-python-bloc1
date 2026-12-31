# a vaut None parce que la fonction utilise print et pas return


#AssertionError
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")


note = float(input("Entrer un note : "))
def mention(note):
    if note>20 or note <0:
        return("invalide")
    elif note >= 16:
        return("tres bien")
    elif note >= 14:
        return("Bien")
    elif note >= 12:
        return("Assez bien")
    elif note >= 10:
        return("Passable")
    else:
        return("Non admis")
print(mention(note))


  
