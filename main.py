import random

def gen_simple(alph: dict, syll: list, diff: int):
    oldword = ""
    newword = ""

    for _ in range(diff):
        oldword = oldword + random.choice(syll)

    i = 0
    while(i < len(oldword)):
        if oldword[i] == "V":
            newword = newword + random.choice(alph["v"])
            i += 1
        elif (i+1 < len(oldword) and oldword[i] == "C" and oldword[i+1] == "C") or (i == len(oldword)-1 and oldword[i] == "C"):
            newword = newword + random.choice(alph["n"])
            i += 1
        elif oldword[i] == "C":
            newword = newword + random.choice(alph["c"])
            i += 1

    return newword

alphabet = {"c":"djhklmnprstv","v":"aeiou","z":"čšžbfzgc","n":"nlrskt"}
syll = ["CVVC","CVC","CVV","VVC","CV","VC","VV","V"]

for _ in range(5):
    print(gen_simple(alphabet, syll, random.choice([1,2])))