def cf(cislo):
    soucet = 0
    cislo_text = str(cislo)
    i = 0
    while i < len(cislo_text):
        soucet += int(cislo_text[i])
        i += 1
    return soucet



x = 15874
print(f"Číslo {x} má ciferný součet {cf(x)}")
