# 1
def tekshir(a,b, c):
    if a > 0 and b > 0 and c > 0:
        return "hamasi musbat"
    else:
        return "manfiy bor"


res = tekshir(7, 5, 8)
print(res)
res1 = tekshir(-4, -5, -1)
print(res1)

3
def a(son):
    if son % 2 == 0:
        return "Juft"
    else:
        return "Toq"


print(a(4))
print(a(5))


# 4
def tekshir(matn):
    if len(matn) > 5 and len(matn) % 2 == 0:
        return "mos keladi"
    else:
        return "mos emas"

res = tekshir("salom")
print(res)

# 5
def tekshir(yosh, kata):
    if yosh < 18:
        return "voyaga yetmagan"
    else:
        if yosh >= 18 and kata == True:
            return "talaba"
        else:
            return "Oddiy fuqaro"

res = tekshir(22, False)
print(res)


# 6
def tekshir(a):
    if a % 3 == 0 or a % 5 == 0:
        return "Mos son"
    else:
        return "Mos emas"

res = tekshir(5)
print(res)


# 7
def qaqbul(login):
    if len(login) < 5 or " " in login:
        return "notogri login"
    else:
        return "togri login"

res = qaqbul("salom")
print(res)

# 9
def tekshir(a):
    if a > 0:
        if a % 2 == 0:
            return "musbat juft"
        else:
            return "musbat toq"
    else:
        return "manfiy yoki nol"

res = tekshir()
print(res)


# 10
def solishtir(matn, matn1):
    if len(matn) == len(matn1):
        return "Uzunligi teng"
    else:
        return "Uzunligi teng emas"

res = solishtir('salom', 'salom')
print(res) 
