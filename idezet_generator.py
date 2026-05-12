import random

def napi_idezet(idezetek):
    while True:
        yield random.choice(idezetek)

idezetek_listaja = [
    "Az egyetlen módja annak, hogy nagyszerű munkát végezz, ha szereted, amit csinálsz.",
    "A siker nem végleges, a kudarc nem végzetes: a folytatáshoz szükséges bátorság az, ami számít.",
    "A jövő azoké, akik hisznek álmaik szépségében.",
    "Nem az számít, amire nézel, hanem az, amit látsz.",
    "A boldogság nem valami készen kapott dolog. A saját cselekedeteidből fakad.",
    "Minden, amit el tudsz képzelni, valóságos.",
    "A nehézségek közepette rejlik a lehetőség."
]

gen = napi_idezet(idezetek_listaja)


print("--- Idézetek a next() függvénnyel ---")
print(next(gen))
print(next(gen))

print("\n--- Idézetek for ciklussal ---")

for _ in range(5):
    print(next(gen))