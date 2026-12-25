#code
alphabet = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]


ALPHABET = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G',
    'H', 'I', 'J', 'K', 'L', 'M', 'N',
    'O', 'P', 'Q', 'R', 'S', 'T', 'U',
    'V', 'W', 'X', 'Y', 'Z'
]

alphabet_revers = alphabet[::-1]
ALPHABET_revers = ALPHABET[::-1]


def codee(code):
    result = []
    for i in code:
        if i in alphabet:
            x = alphabet.index(i)
            y = alphabet_revers[x]
            result.append(y)
        elif i in ALPHABET:
            x = ALPHABET.index(i)
            y = ALPHABET_revers[x]
            result.append(y)
        else:
            result.append(i)
    
    print("".join(result))

code = input("code: ")
codee(code)
