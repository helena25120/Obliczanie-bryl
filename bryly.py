
import math


def bryly()->None:
    while True:
        print("a -- pp bryl")
        print("b -- objetosci bryl")
        print("e -- Exit")
        inp = input().lower().strip()

        if inp == "a":
            jakie_pp()
        elif inp == "b":
            jakie_obj()
        elif inp == "e":
            print("Exit")
            break


# --------------------------------------------------
# POLA POWIERZCHNI BRYL


def pp_szescianu(a:float)->float:
    return 6*a**2


def pp_prostopadloscianu(a:float, b:float, c:float)->float:
    return 2*a*b+2*a*c+2*b*c


def pp_graniastoslupa(a:float, b:float, h:float)->float:
    return 2*a*b+2*a*h+2*b*h


def pp_graniastoslupa_trojkat(a:float, b:float, c:float, h:float, H:float)->float:
    return a*h+(a+b+c)*H


def pp_walca(r:float, h:float)->float:
    return 2*math.pi*r**2+2*math.pi*r*h


def pp_kuli(r:float)->float:
    return 4*math.pi*r**2


def pp_stozka(r:float, l:float)->float:
    return math.pi*r**2+math.pi*r*l


def legenda_pp()->None:
    print("a -- pp_szescianu")
    print("b -- pp_prostopadloscianu")
    print("c -- pp_graniastoslupa")
    print("d -- pp_graniastoslupa_trojkat")
    print("e -- pp_walca")
    print("f -- pp_kuli")
    print("g -- pp_stozka")
    print("m -- Exit")


def jakie_pp()->None:
    while True:
        legenda_pp()
        inp = input().lower().strip()

        if inp == "m":
            print("Exit")
            break
        elif inp == "a":
            a = float(input("a = "))
            print(f"dla {a} pp_szescianu = {pp_szescianu(a)}")
        elif inp == "b":
            a = float(input("a = "))
            b = float(input("b = "))
            c = float(input("c = "))
            print(f"dla {a} {b} {c} pp_prostopadloscianu = {pp_prostopadloscianu(a,b,c)}")
        elif inp == "c":
            a = float(input("a = "))
            b = float(input("b = "))
            h = float(input("h = "))
            print(f"dla {a} {b} {h} pp_graniastoslupa = {pp_graniastoslupa(a,b,h)}")
        elif inp == "d":
            a = float(input("a = "))
            b = float(input("b = "))
            c = float(input("c = "))
            h = float(input("h = "))
            H = float(input("H = "))
            print(f"dla {a} {b} {c} {h} {H} pp_graniastoslupa_trojkat = {pp_graniastoslupa_trojkat(a,b,c,h,H)}")
        elif inp == "e":
            r = float(input("r = "))
            h = float(input("h = "))
            print(f"dla {r} {h} pp_walca = {pp_walca(r,h)}")
        elif inp == "f":
            r = float(input("r = "))
            print(f"dla {r} pp_kuli = {pp_kuli(r)}")
        elif inp == "g":
            r = float(input("r = "))
            l = float(input("l = "))
            print(f"dla {r} {l} pp_stozka = {pp_stozka(r,l)}")


# --------------------------------------------------
# OBJETOSCI BRYL


def obj_szescianu(a:float)->float:
    return a**3


def obj_prostopadloscianu(a:float, b:float, c:float)->float:
    return a*b*c


def obj_graniastoslupa(a:float, b:float, h:float)->float:
    return a*b*h


def obj_graniastoslupa_trojkat(a:float, h:float, H:float)->float:
    return a*h*H/2


def obj_walca(r:float, h:float)->float:
    return math.pi*r**2*h


def obj_kuli(r:float)->float:
    return (4*math.pi*r**3)/3


def obj_stozka(r:float, h:float)->float:
    return (math.pi*r**2*h)/3


def legenda_obj()->None:
    print("a -- obj_szescianu")
    print("b -- obj_prostopadloscianu")
    print("c -- obj_graniastoslupa")
    print("d -- obj_graniastoslupa_trojkat")
    print("e -- obj_walca")
    print("f -- obj_kuli")
    print("g -- obj_stozka")
    print("m -- Exit")


def jakie_obj()->None:
    while True:
        legenda_obj()
        inp = input().lower().strip()

        if inp == "m":
            print("Exit")
            break
        elif inp == "a":
            a = float(input("a = "))
            print(f"dla {a} obj_szescianu = {obj_szescianu(a)}")
        elif inp == "b":
            a = float(input("a = "))
            b = float(input("b = "))
            c = float(input("c = "))
            print(f"dla {a} {b} {c} obj_prostopadloscianu = {obj_prostopadloscianu(a,b,c)}")
        elif inp == "c":
            a = float(input("a = "))
            b = float(input("b = "))
            h = float(input("h = "))
            print(f"dla {a} {b} {h} obj_graniastoslupa = {obj_graniastoslupa(a,b,h)}")
        elif inp == "d":
            a = float(input("a = "))
            h = float(input("h = "))
            H = float(input("H = "))
            print(f"dla {a} {h} {H} obj_graniastoslupa_trojkat = {obj_graniastoslupa_trojkat(a,h,H)}")
        elif inp == "e":
            r = float(input("r = "))
            h = float(input("h = "))
            print(f"dla {r} {h} obj_walca = {obj_walca(r,h)}")
        elif inp == "f":
            r = float(input("r = "))
            print(f"dla {r} obj_kuli = {obj_kuli(r)}")
        elif inp == "g":
            r = float(input("r = "))
            h = float(input("h = "))
            print(f"dla {r} {h} obj_stozka = {obj_stozka(r,h)}")


# --------------------------------------------------

bryly()
