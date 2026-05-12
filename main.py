szavak = ["hajó", "ló", "szerszám", "aktatáska", "bicikli", "nyúl", "diagram"]

eredmeny = [szo.upper() for szo in szavak if len(szo) <= 5]
print(eredmeny)
