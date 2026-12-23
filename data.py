alphabet = {
    "c":"djhklmnprstv",
    "v":"aeiouäöü",
    "z":"čšžbfzgc",
    "n":"nlrskt"
    }
vowel_rows = {
    "v_neutral":"ei",
    "v_back":"aou",
    "v_front":"äöü",
}

fully_open = ["VV","V"]
init_covered = ["CVV","CV"]
final_covered = ["VVC","VC"]
fully_closed = ["CVVC","CVC"]
syllables = [fully_open,init_covered,final_covered,fully_closed]