def qollash(f, royxat):
    natija = []
    for element in royxat:
        natija.append(f(element))
    return natija
print(qollash(abs, [-2, 3]))