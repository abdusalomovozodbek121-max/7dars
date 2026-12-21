amallar = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "**": lambda a, b: a ** b
}
a = int(input("1-son: "))
amal = input("Amal: ")
b = int(input("2-son: "))

if amal == "/" and b == 0:
    print("0 ga bo'lish mumkin emas")
else:
    print(amallar[amal](a, b))