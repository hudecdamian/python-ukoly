# trojuhelnik.py

def trojuhelnik(vyska):
    radek = 0
    while radek < vyska:
        mezery = " " * (vyska - radek - 1)
        hvezdicky = "*" * (2 * radek + 1)
        print(mezery + hvezdicky)
        radek += 1

opakovat = True
while opakovat:
    trojuhelnik(6)
    odpoved = input("Chceš nakreslit další obrazec? [ano / ne]: ")
    if odpoved != "ano":
        opakovat = False
