import sys
import collections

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

def rotate_90(delta):
    return (delta[1], -delta[0])

def get_square(m, point1, point2):
    delta = (point2[0] - point1[0], point2[1] - point1[1])
    delta = rotate_90(delta)
    point3 = (point2[0] + delta[0], point2[1] + delta[1])
    delta = rotate_90(delta)
    point4 = (point3[0] + delta[0], point3[1] + delta[1])

    is_square = m.get(point1) == '#' and m.get(point2) == '#' and m.get(point3) == '#' and m.get(point4) == '#'
    points = [point1, point2, point3, point4]

    return is_square, points

def main():

    lines = read_input(sys.argv[1])
    field = Matrix(lines)

    result = 0
    seen = collections.defaultdict(int)
    for i in range(0, field.n * field.m):
        for j in range(i + 1, field.m * field.m):
            p1 = (i // field.m, i % field.m)
            p2 = (j // field.m, j % field.m)
            if field.get(p1) == '#' and field.get(p2) == '#':
                is_square, points = get_square(field, p1, p2)
                points = tuple(sorted(points))
                if is_square and not seen[points]:
                    result += 1
                    seen[points] = 1

    print('result =', result)

if __name__ == "__main__":
    main()
