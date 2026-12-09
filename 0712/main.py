# Vybere ze seznamu všechny nezáporné hodnoty.
def vyfiltruj_nezaporne(seznam):
    platne = []  # Zde se budou ukládat vyhovující prvky.
    index = 0

    # Projde všechny prvky seznamu jeden po druhém.
    while index < len(seznam):
        prvek = seznam[index]

        # Hodnota je nezáporná, pokud je větší nebo rovna nule.
        if prvek >= 0:
            platne.append(prvek)

        index += 1

    return platne


# Zadání, na kterém funkci vyzkoušíme.
vstupni_data = [10, -5, 23, -1, 0, 8, -12]
print(vyfiltruj_nezaporne(vstupni_data))