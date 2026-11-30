def cifra_na_znak(hodnota):
    if 0 <= hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"
    return ""

def preved_soustavu(cislo, zaklad):
    if cislo < 0:
        return None
    
    podporovane_zaklady = [2, 8, 10, 16]
    if zaklad not in podporovane_zaklady:
        return None
        
    if cislo == 0:
        return "0"
        
    vysledek = ""
    aktualni = cislo
    
    while aktualni > 0:
        zbytek = aktualni % zaklad
        cifra = cifra_na_znak(zbytek)
        vysledek = cifra + vysledek
        aktualni = aktualni // zaklad
        
    return vysledek

print("PŘEVODNÍK IT ČÍSELNÝCH SOUSTAV")
print()

print("DEC\t|\tBIN\t|\tOCT\t|\tHEX")
print("-" * 45)

aktualni_cislo = 0
konecny_interval = 16

while aktualni_cislo <= konecny_interval:
    dec_val = preved_soustavu(aktualni_cislo, 10)
    bin_val = preved_soustavu(aktualni_cislo, 2)
    oct_val = preved_soustavu(aktualni_cislo, 8)
    hex_val = preved_soustavu(aktualni_cislo, 16)
    
    print(dec_val + "\t|\t" + bin_val + "\t|\t" + oct_val + "\t|\t" + hex_val)
    
    aktualni_cislo = aktualni_cislo + 1

print("-" * 45)
print()