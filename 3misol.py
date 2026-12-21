from functools import reduce
sozlar = ["Men", "Python", "o'rganyapman"]
natija = reduce(lambda a, b: a + " " + b, sozlar)
print(natija)