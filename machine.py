

from math import floor


class Roater:
    def __init__(self, wiring, turnover, start):
        self.wiring = wiring
        self.turnover = turnover
        self.start = start

# Rotor_I = ["EKMFLGDQVZNTOWYHXUSPAIBRCJ"]
# Rotor_I = ['E', 'K', 'M', 'F', 'L', 'G', 'D', 'Q', 'V', 'Z', 'N', 'T', 'O', 'W', 'Y', 'H', 'X', 'U', 'S', 'P', 'A', 'I', 'B', 'R', 'C', 'J']
# Rotor_I = [20, 22, 24, 6, 0, 3, 5, 15, 21, 25, 1, 4, 2, 10, 12, 19, 7, 23, 18, 11, 17, 8, 13, 16, 14, 9]
# Rotor_I_Noch = 'Q'
# Rotor_I_Noch = 7

rotor_I = Roater([20, 22, 24, 6, 0, 3, 5, 15, 21, 25, 1, 4, 2, 10, 12, 19, 7, 23, 18, 11, 17, 8, 13, 16, 14, 9], 7, 0)

rotor_II = Roater([0, 9, 15, 2, 25, 22, 17, 11, 5, 1, 3, 10, 14, 19, 24, 20, 16, 6, 4, 13, 7, 23, 12, 8, 21, 18], 25, 0)

rotor_III = Roater([19, 0, 6, 1, 15, 2, 18, 3, 16, 4, 20, 5, 21, 13, 25, 7, 24, 8, 23, 9, 22, 11, 17, 10, 14, 12], 11, 0)

rotor_IV = Roater([7, 25, 22, 21, 0, 17, 19, 13, 11, 6, 20, 15, 23, 16, 2, 4, 9, 12, 1, 18, 10, 3, 24, 14, 8, 5], 6, 0)

rotor_V = Roater([16, 2, 24, 11, 23, 22, 4, 13, 5, 19, 25, 14, 18, 12, 21, 9, 20, 3, 10, 6, 8, 0, 17, 15, 7, 1], 1, 0)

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


def encode(roaters: list[Roater], message: str):
    message = message.replace(' ', '')
    message = message.upper()
    message = list(message)

    cypher = []

    for i, letter in enumerate(message):
        current = letters.index(letter)

        pos1 = (roaters[0].start + i) % 26

        # print(pos1)

        pos2 = floor((roaters[1].start + roaters[0].turnover + i)/26) % 26

        pos3 = floor((roaters[2].start + roaters[1].turnover + i)/26**2) % 26

        encode_1 = (pos1 + current) % 26

        val = roaters[0].wiring[encode_1]

        encode_2 = (pos2 + val) % 26

        val = roaters[1].wiring[encode_2]

        encode_3 = (pos3 + val) % 26

        val = roaters[2].wiring[encode_3]

        encode_4 = val

        val = roaters[2].wiring[encode_4]

        encode_5 = (pos3 + val) % 26

        val = roaters[1].wiring[encode_5]

        encode_6 = (pos2 + val) % 26

        val = roaters[0].wiring[encode_6]

        cypher.append(letters[val])





        # a = roaters[0][current]

        # print(pos1, pos2, pos3)

    # print(cypher)

    s = ''

    for c in cypher:
        s += c

    print(s)

    return s



# encode(roaters=[rotor_I, rotor_II, rotor_III], message='Standard military Enigma')



test = "The quick brown fox jumps over the lazy dog"

output = encode(roaters=[rotor_I, rotor_II, rotor_III], message=test)

encode(roaters=[rotor_I, rotor_II, rotor_III], message=output)

# new_order = []

# for letter in Letters:
#     if letter in Rotor_V:
#         index = Rotor_V.index(letter)
#         new_order.append(index)


# print(Rotor_V.index(Rotor_V_Noch))

# print(new_order)
# print(len(new_order))
# print(Rotor_V)
# print(list("VZBRGITYUPSDNHLXAWMJQOFECK"))



# print(len(Letters))