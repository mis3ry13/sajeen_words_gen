from data import *
import generators
import random

def main():
    for i in range(40):
        print(
            i,
            generators.gen_native_noun(
            alphabet,
            vowel_rows,
            syllables,
            random.choice([1,2])),
            )

if __name__ == "__main__":
    main()