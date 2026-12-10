from math import floor
import time


class Roater:
    def __init__(self, start: int, turnover: int, wiring: list[int]):
        self.start = start
        self.turnover = turnover
        self.wiring = wiring

class Reflector:
    def __init__(self, wiring: list[int]):
        self.wiring = wiring

# Rotor_I = ["EKMFLGDQVZNTOWYHXUSPAIBRCJ"]
# Rotor_I = ['E', 'K', 'M', 'F', 'L', 'G', 'D', 'Q', 'V', 'Z', 'N',
# 'T', 'O', 'W', 'Y', 'H', 'X', 'U', 'S', 'P', 'A', 'I', 'B', 'R', 'C',
# 'J']
# Rotor_I = [20, 22, 24, 6, 0, 3, 5, 15, 21, 25, 1, 4, 2, 10, 12, 19,
# 7, 23, 18, 11, 17, 8, 13, 16, 14, 9]
# Rotor_I_Noch = 'Q'
# Rotor_I_Noch = 7

rotor_I = Roater(0, 16, [4, 10, 12, 5, 11, 6, 3, 16, 21, 25, 13, 19, 14, 22, 24, 7, 23, 20, 18, 15, 0, 8, 1, 17, 2, 9])

rotor_II = Roater(0, 4, [0, 9, 3, 10, 18, 8, 17, 20, 23, 1, 11, 7, 22, 19,12, 2, 16, 6, 25, 13, 15, 24, 5, 21, 14, 4])

rotor_III = Roater(0, 21, [1, 3, 5, 7, 9, 11, 2, 15, 17, 19, 23, 21, 25, 13, 24, 4, 8, 22, 6, 0, 10, 12, 20, 18, 16, 14])

rotor_IV = Roater(0, 6, [4, 18, 14, 21, 15, 25, 9, 0, 24, 16, 20, 8, 17, 7, 23, 11, 13, 5, 19, 6, 10, 3, 2, 12, 22, 1])

rotor_V = Roater(0, 1, [21, 25, 1, 17, 6, 8, 19, 24, 20, 15, 18, 3, 13, 7, 11, 23, 0, 22, 12, 9, 16, 14, 5, 4, 2, 10])

# Rotor_II = ["AJDKSIRUXBLHWTMCQGZNPYFVOE"]
# Rotor_II = ['A', 'J', 'D', 'K', 'S', 'I', 'R', 'U', 'X', 'B', 'L', 'H', 'W', 'T', 'M', 'C', 'Q', 'G', 'Z', 'N', 'P', 'Y', 'F', 'V', 'O', 'E']
# Roter_II = [0, 9, 15, 2, 25, 22, 17, 11, 5, 1, 3, 10, 14, 19, 24, 20, 16, 6, 4, 13, 7, 23, 12, 8, 21, 18]
# Rotor_II_Noch = 'E'
# Rotor_II_Noch = 25

# Rotor_III = ["BDFHJLCPRTXVZNYEIWGAKMUSQO"]
# Rotor_III = ['B', 'D', 'F', 'H', 'J', 'L', 'C', 'P', 'R', 'T', 'X', 'V', 'Z', 'N', 'Y', 'E', 'I', 'W', 'G', 'A', 'K', 'M', 'U', 'S', 'Q', 'O']
# Rotor_III = [19, 0, 6, 1, 15, 2, 18, 3, 16, 4, 20, 5, 21, 13, 25, 7, 24, 8, 23, 9, 22, 11, 17, 10, 14, 12]
# Rotor_III_Noch = 'V'
# Rotor_III_Noch = 11

# Rotor_IV = ["ESOVPZJAYQUIRHXLNFTGKDCMWB"]
# Rotor_IV = ['E', 'S', 'O', 'V', 'P', 'Z', 'J', 'A', 'Y', 'Q', 'U', 'I', 'R', 'H', 'X', 'L', 'N', 'F', 'T', 'G', 'K', 'D', 'C', 'M', 'W', 'B']
# Rotor_IV = [7, 25, 22, 21, 0, 17, 19, 13, 11, 6, 20, 15, 23, 16, 2, 4, 9, 12, 1, 18, 10, 3, 24, 14, 8, 5]
# Rotor_IV_Noch = 'J'
# Rotor_IV_Noch = 6

# Rotor_V = ["VZBRGITYUPSDNHLXAWMJQOFECK"]
# Rotor_V = ['V', 'Z', 'B', 'R', 'G', 'I', 'T', 'Y', 'U', 'P', 'S', 'D', 'N', 'H', 'L', 'X', 'A', 'W', 'M', 'J', 'Q', 'O', 'F', 'E', 'C', 'K']
# Rotor_V = [16, 2, 24, 11, 23, 22, 4, 13, 5, 19, 25, 14, 18, 12, 21, 9, 20, 3, 10, 6, 8, 0, 17, 15, 7, 1]
# Rotor_V_Noch = 'Z'
# Rotor_V_Noch = 1

letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
           "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

reflector_b = Reflector([24, 17, 20, 7, 16, 18, 11, 3, 15, 23, 13, 6, 14, 10, 12, 8, 4, 1, 5, 25, 2, 22, 21, 9, 0, 19])


def encode(roaters: list[Roater], message: str):
    message = message.replace(' ', '')
    message = message.upper()
    message = list(message)

    cypher = []

    for i, letter in enumerate(message):

        i += 1

        pos1 = (roaters[0].start + i) % 26

        pos2 = (floor((i + (25 - roaters[0].turnover))/26) + roaters[1].start) % 26

        pos3 = (floor((i + (25 - roaters[1].turnover))/26**2) + roaters[2].start) % 26

        current = letters.index(letter)

        encode_1 = (pos1 + current) % 26

        val = roaters[0].wiring[encode_1]

        val = (val - pos1) % 26

        l = letters[val]

        encode_2 = (pos2 + val) % 26

        val = roaters[1].wiring[encode_2]

        val = (val - pos2) % 26

        l = letters[val]

        encode_3 = (pos3 + val) % 26

        val = roaters[2].wiring[encode_3]

        val = (val - pos3) % 26

        l = letters[val]

        val = reflector_b.wiring[val]

        l = letters[val]

        encode_4 = (pos3 + val) % 26

        val = roaters[2].wiring.index(encode_4)

        val = (val - pos3) % 26

        l = letters[val]

        encode_5 = (pos2 + val) % 26

        val = roaters[1].wiring.index(encode_5)

        val = (val - pos2) % 26

        l = letters[val]

        encode_6 = (pos1 + val) % 26

        val = roaters[0].wiring.index(encode_6)

        val = (val - pos1) % 26

        l = letters[val]

        # print("Rotors positions: ", letters[pos3], letters[pos2], letters[pos1], " | ", letter, " -> ", l)

        cypher.append(letters[val])

    s = ''

    for c in cypher:
        s += c

    return s


test = "The quick brown fox jumps over the lazy dog"

# test = "THEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOGTHEQUICKBROWNFOXJUMPSOVERTHELAZYDOG"

# test = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"

# test = "Hello Dennis"
start = time.time()

test = "OPCILLAZFXLQTDNLGGLEKDIZOKQKGXIEZKD"

# for i in range(1, 1_000_000):
output = encode(roaters=[rotor_III, rotor_II, rotor_I], message=test)

end = time.time()

elapsed = end - start
print(f"Elapsed time: {elapsed:.2f} seconds")

print(output)

# output = encode(roaters=[rotor_III, rotor_II, rotor_I], message=output)

# print(output)