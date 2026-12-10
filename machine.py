from math import floor

class Roater:
    def __init__(self, turnover: int, wiring: list[int], name: str):
        self.turnover = turnover
        self.wiring = wiring
        self.name = name

    def __str__(self):
        return self.name

class Reflector:
    def __init__(self, wiring: list[int]):
        self.wiring = wiring

LETTERS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

ROTOR_I = Roater(16, [4, 10, 12, 5, 11, 6, 3, 16, 21, 25, 13, 19, 14, 22, 24, 7, 23, 20, 18, 15, 0, 8, 1, 17, 2, 9], "ROTOR_I")
ROTOR_II = Roater(4, [0, 9, 3, 10, 18, 8, 17, 20, 23, 1, 11, 7, 22, 19,12, 2, 16, 6, 25, 13, 15, 24, 5, 21, 14, 4], "ROTOR_II")
ROTOR_III = Roater(21, [1, 3, 5, 7, 9, 11, 2, 15, 17, 19, 23, 21, 25, 13, 24, 4, 8, 22, 6, 0, 10, 12, 20, 18, 16, 14], "ROTOR_III")
ROTOR_IV = Roater(9, [4, 18, 14, 21, 15, 25, 9, 0, 24, 16, 20, 8, 17, 7, 23, 11, 13, 5, 19, 6, 10, 3, 2, 12, 22, 1], "ROTOR_IV")
ROTOR_V = Roater(25, [21, 25, 1, 17, 6, 8, 19, 24, 20, 15, 18, 3, 13, 7, 11, 23, 0, 22, 12, 9, 16, 14, 5, 4, 2, 10], "ROTOR_V")

REFLECTOR_B = Reflector([24, 17, 20, 7, 16, 18, 11, 3, 15, 23, 13, 6, 14, 10, 12, 8, 4, 1, 5, 25, 2, 22, 21, 9, 0, 19])

def run(message: str, roaters: list[Roater] | tuple[Roater], startPositions: list[int] | tuple[int], reflector: Reflector) -> str:
    message = message.replace(' ', '')
    message = message.upper()
    message = list(message)

    output = []

    if len(roaters) != len(startPositions):
        raise ValueError

    if isinstance(roaters, tuple):
        roaters = list(roaters)

    if isinstance(startPositions, tuple):
        startPositions = list(roaters)

    for i, letter in enumerate(message):
        i += 1

        roaterPositions = []

        for j, startPosition in enumerate(list(reversed(startPositions))):
            pos = 0

            if j == 0:
                pos = (startPosition + i) % 26
            else:
                pos = (floor((i + (25 - roaters[-j].turnover))/26**j) + startPosition) % 26

            roaterPositions.append(pos)

        roaterPositions = list(reversed(roaterPositions))

        current = LETTERS.index(letter)

        for j in range(len(roaterPositions)):
            j += 1

            current = (roaterPositions[-j] + current) % 26

            current = roaters[-j].wiring[current]

            current = (current - roaterPositions[-j]) % 26

            v=LETTERS[current]

        current = reflector.wiring[current]

        for j in range(len(roaterPositions)):
            current = (roaterPositions[j] + current) % 26
            current = roaters[j].wiring.index(current)
            current = (current - roaterPositions[j]) % 26

        output.append(LETTERS[current])

    s = ''

    for c in output:
        s += c

    return s
