def prumer (seznam):
    pocet_teplot = len(seznam)
    soucet = 0
    index = 0
    while index < pocet_teplot:
        soucet += seznam[index]
        index += 1
    return soucet / pocet_teplot

teploty = [5, 5.2, 7.6, 6.5, 2.7, 0, -2.4]
print(teploty.append(10.5))
teploty.reverse()
teploty.sort()
print(teploty)
print(prumer(teploty))
print(prumer ([5, 5.2, 7.6]))
