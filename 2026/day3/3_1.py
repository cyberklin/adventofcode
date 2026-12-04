import sys

def read_input(fname):
    lines = []
    with open(fname) as f:
        lines = [line.rstrip('\n') for line in f]
            
    return lines

class Matrix: 
    DEFAULT = '.'

    def __init__(self, lines):
        self.data = lines
        self.n = len(lines)
        self.m = len(lines[0]) if self.n else 0

    def get(self, coords):
        i, j = coords
        valid = i >= 0 and i < self.n and j >= 0 and j < self.m
        return self.data[i][j] if valid else self.DEFAULT

    def print(self):
        for i in range(0, self.n):
            for j in range(0, self.m):
                print(self.data[i][j], end='')
            print()



def is_square(m, topleft, topright):
    size = topright[1] - topleft[1]
    bottonleft = (topleft[0] + size, topleft[1])
    bottonright = (topleft[0] + size, topright[1])
    return m.get(topleft) == '#' and m.get(topright) == '#' and m.get(bottonleft) == '#' and m.get(bottonright) == '#'

def main():

    lines = read_input(sys.argv[1])
    field = Matrix(lines)

    result = 0
    for i in range(0, field.n):
        for j in range(0, field.m):
            for j2 in range(j + 1, field.m):
                if is_square(field, (i, j), (i, j2)):
                    result += 1

    print('result =', result)

if __name__ == "__main__":
    main()
