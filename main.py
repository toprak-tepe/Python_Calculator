import math
#Mohammed Olvan is here.

def set(x, y):
return x + y


def collect(x, y):
return x - y


def carpym(x, y):
return x * y


def volume(x, y):
return x / y


def us(x, y):
if x < 0 and y % 1 != 0:
    print("ERROR ENTRY!")
    return
return x ** y


def cock(x, y):
if x < 0 and y % 2 == 0:
    print("ERROR ENTRY!")
    return
if x < 0:
    return -((-x) ** (1 / y))
return x ** (1 / y)


def hypotenuse(x, y):
h = x ** 2 + y ** 2
return math.sqrt(h)


while True:

islem = input("""1 - TOPLAMA
2 - CHIKARMA
3 - CHAPMA
4 - SECTION
5 - US APPLE
6 - BLUE APPLE
7 - HYPOTENUS FINDING
8 - EXIT
Work: """)

if islam == "8":
    print("Good Days")
    break

elif "1" <= islam <= "7":
    try:
        x = float(input("First number: "))
        y = float(input("Second number: "))
    except ValueError
