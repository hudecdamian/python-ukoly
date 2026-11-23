# čtverec.py

def ctverec(strana):
    radek  = 0
    while radek < strana:
        print("*" * strana)
        radek += 1

def ctverec_duty(strana):
    radek  = 0
    while radek < strana:
        if radek == 0 or radek == strana - 1:
            print("*" * strana)
        else:
            print("*" + " " * (strana - 2) + "*")
        radek += 1

opakovat = True
while opakovat:
    ctverec_duty(5)
    odpoved = input("Chceš nakreslit další obrazec? [ano / ne]")
    if odpoved != "ano":
        opakovat = False
    else:
        opakovat = True

