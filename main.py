from data import *
import generators

def main():
    for _ in range(50):
        print(generators.gen_native(alphabet,syllables,2))

if __name__ == "__main__":
    main()