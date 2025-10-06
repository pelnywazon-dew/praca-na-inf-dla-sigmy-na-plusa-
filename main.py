import math
PI = math.pi

print("a - pola i obwody figur płaskich, b - pola powierzchni i objętości brył, c - dodatkowe wzory")
inp = input("---: ")

# FIGURY PŁASKIE
if inp == "a":
    print("a - kwadrat b - prostokąt c - równoległobok d - trapez e - trójkąt f - trójkąt równoboczny g - koło h - romb")
    inp = input("---: ")

    if inp == "a":
        a = float(input("a = "))
        print(f"Pole kwadratu P = {a**2}")
        print(f"Obwód kwadratu O = {4*a}")

    elif inp == "b":
        a = float(input("a = "))
        b = float(input("b = "))
        print(f"Pole prostokąta P = {a*b}")
        print(f"Obwód prostokąta O = {2*a+2*b}")

    elif inp == "c":
        a = float(input("a = "))
        b = float(input("b = "))
        h = float(input("h = "))
        print(f"Pole równoległoboku P = {a*h}")
        print(f"Obwód równoległoboku O = {2*a+2*b}")

    elif inp == "d":
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        d = float(input("d = "))
        h = float(input("h = "))
        print(f"Pole trapezu P = {(a+b)*h*0.5}")
        print(f"Obwód trapezu O = {a+b+c+d}")

    elif inp == "e":
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        h = float(input("h = "))
        print(f"Pole trójkąta P = {0.5*a*h}")
        print(f"Obwód trójkąta O = {a+b+c}")

    elif inp == "f":
        a = float(input("a = "))
        print(f"Pole trójkąta równobocznego P = {(a**2*math.sqrt(3))/4}")
        print(f"Obwód trójkąta równobocznego O = {3*a}")
        print(f"Wysokość h = {a*math.sqrt(3)/2}")

    elif inp == "g":
        r = float(input("r = "))
        print(f"Pole koła P = {PI*r**2}")
        print(f"Obwód koła O = {2*PI*r}")

    elif inp == "h":
        a = float(input("a = "))
        h = float(input("h = "))
        print(f"Pole rombu P = {a*h}")
        print(f"Obwód rombu O = {4*a}")

    else:
        print("Nie ma takiej komendy")

# BRYŁY
elif inp == "b":
    print("a - sześcian b - prostopadłościan c - graniastosłup d - ostrosłup e - walec f - stożek g - kula")
    inp = input("---: ")

    if inp == "a":
        a = float(input("a = "))
        print(f"Pole powierzchni Pc = {6*a**2}")
        print(f"Objętość V = {a**3}")

    elif inp == "b":
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        print(f"Pole powierzchni Pc = {2*a*b + 2*a*c + 2*b*c}")
        print(f"Objętość V = {a*b*c}")

    elif inp == "c":
        Pp = float(input("Pp = "))
        Pb = float(input("Pb = "))
        H = float(input("H = "))
        print(f"Pole powierzchni Pc = {2*Pp + Pb}")
        print(f"Objętość V = {Pp*H}")

    elif inp == "d":
        Pp = float(input("Pp = "))
        Pb = float(input("Pb = "))
        H = float(input("H = "))
        print(f"Pole powierzchni Pc = {Pp + Pb}")
        print(f"Objętość V = {(1/3)*Pp*H}")

    elif inp == "e":
        r = float(input("r = "))
        H = float(input("H = "))
        print(f"Pole powierzchni Pc = {2*PI*r**2 + 2*PI*r*H}")
        print(f"Objętość V = {PI*r**2*H}")

    elif inp == "f":
        r = float(input("r = "))
        l = float(input("l = "))
        H = float(input("H = "))
        print(f"Pole powierzchni Pc = {PI*r**2 + PI*r*l}")
        print(f"Objętość V = {(1/3)*PI*r**2*H}")

    elif inp == "g":
        r = float(input("r = "))
        print(f"Pole powierzchni Pc = {4*PI*r**2}")
        print(f"Objętość V = {(4/3)*PI*r**3}")

    else:
        print("Nie ma takiej komendy")

# DODATKOWE WZORY
elif inp == "c":
    print("a - przekątna kwadratu b - twierdzenie Pitagorasa c - wysokość trójkąta równobocznego")
    inp = input("---: ")

    if inp == "a":
        a = float(input("a = "))
        print(f"d = {a*math.sqrt(2)}")

    elif inp == "b":
        a = float(input("a = "))
        b = float(input("b = "))
        print(f"c = {math.sqrt(a**2 + b**2)}")

    elif inp == "c":
        a = float(input("a = "))
        print(f"h = {a*math.sqrt(3)/2}")

    else:
        print("Nie ma takiej komendy")

else:
    print("Nie ma takiej komendy")