# Převede číselnou hodnotu zbytku na znak použitelný v soustavě.
def cifra_na_znak(hodnota):
    # Číslice 0 až 9 zapisujeme běžným způsobem jako text.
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

# Převede nezáporné celé číslo do dvojkové, osmičkové, desítkové nebo šestnáctkové soustavy.
def preved_soustavu(cislo, zaklad):
    # Záporná čísla a nepodporované základy program nepřijímá.
    if cislo < 0:
        return None
    
    podporovane_zaklady = [2, 8, 10, 16]
    if zaklad not in podporovane_zaklady:
        return None
        
    if cislo == 0:
        return "0"

    # Výsledné cifry budeme skládat postupně zleva doprava.
    vysledek = ""
    aktualni = cislo

    # Opakovaně zjistíme zbytek po dělení základem soustavy.
    while aktualni > 0:
        zbytek = aktualni % zaklad
        cifra = cifra_na_znak(zbytek)
        # Novou cifru vložíme před dosud vytvořenou část výsledku.
        vysledek = cifra + vysledek
        aktualni = aktualni // zaklad
        
    return vysledek

# Vypíše název programu a záhlaví tabulky.
print("PŘEVODNÍK IT ČÍSELNÝCH SOUSTAV")
print()

print("DEC\t|\tBIN\t|\tOCT\t|\tHEX")
print("-" * 45)

aktualni_cislo = 0
konecny_interval = 16

# Smyčka projde všechna čísla od 0 do 16.
while aktualni_cislo <= konecny_interval:
    # Pro jedno číslo vytvoříme jeho zápis ve všech čtyřech soustavách.
    dec_val = preved_soustavu(aktualni_cislo, 10)
    bin_val = preved_soustavu(aktualni_cislo, 2)
    oct_val = preved_soustavu(aktualni_cislo, 8)
    hex_val = preved_soustavu(aktualni_cislo, 16)
    
    # Spojení textů s tabulátory vytvoří sloupce tabulky.
    print(dec_val + "\t|\t" + bin_val + "\t|\t" + oct_val + "\t|\t" + hex_val)

    aktualni_cislo = aktualni_cislo + 1

print("-" * 45)
print()