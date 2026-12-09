abeceda = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", 
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
]

morseovka = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--", 
    "-.", "---", ".--.", "--.-", ".-.", "..", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
]

def no_diakr(pismeno):
    s_diakritikou = ["Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž"]
    bez_diakritiky = ["A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z"]
    i = 0
    while i < len(s_diakritikou):
        if pismeno == s_diakritikou[i]:
            pismeno = bez_diakritiky[i]
            break
        i += 1
    return pismeno

pismeno = "Ř"
print(f"Písmeno {pismeno}: náhrada {no_diakr(pismeno)}")
