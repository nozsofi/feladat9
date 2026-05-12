szamok = [-5, 3, 0, 12, -2, 7, 10, -8, 4]

pozitiv_tizszeres = (szam * 10 for szam in szamok if szam > 0)

print("A pozitív számok tízszerese:")
for ertek in pozitiv_tizszeres:
    print(ertek)