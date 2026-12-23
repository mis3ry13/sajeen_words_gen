import random

def gen_native_noun(alph: dict, vowelr: dict, syll: list, diff: int):
    oldword = ""
    newword = ""

    for _ in range(diff):
        if len(oldword) > 0 and oldword[len(oldword)-1] == "V":
            oldword = oldword + syll[random.choice([1,3])][random.choice([0,1])]
        else:
            oldword = oldword + syll[random.choice([0,1,2,3])][random.choice([0,1])]

    garmony_mode = 0
    vowel = random.choice(alph["v"])
    if vowel in list(vowelr.values())[2]:
            garmony_mode = 1
    else:
        garmony_mode = 0   

    i = 0
    while(i < len(oldword)):
        if oldword[i] == "V":
            if garmony_mode == 1:
                newword = newword + random.choice(list(vowelr.values())[random.choice([0,2])])
                i += 1
            else:
                newword = newword + random.choice(list(vowelr.values())[random.choice([0,1])])
                i += 1
        elif (i+1 < len(oldword) and oldword[i] == "C" and oldword[i+1] == "C") or (i == len(oldword)-1 and oldword[i] == "C"):
            newword = newword + random.choice(alph["n"])
            i += 1
        elif oldword[i] == "C":
            newword = newword + random.choice(alph["c"])
            i += 1

    return newword