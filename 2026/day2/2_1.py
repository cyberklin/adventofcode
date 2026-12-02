import sys
import collections

def calc_distances(pattern):
    dist = collections.defaultdict(lambda: collections.defaultdict(int))

    double = pattern * 2

    for i in range(0, len(pattern)):
        start = pattern[i]
        for j in range(i + 1, i + len(pattern) + 1):
            end = double[j]
            dist[start][end] = j - i

    return dist

def main():

    fname = sys.argv[1]

    PATTERN = 'roygbv'
    distances = calc_distances(PATTERN)

    result = 0
    with open(fname) as f:
        line = f.readline().rstrip('\n')
        cur = 'r'
        for i in range(0, len(line)):
            next = line[i]
            result += distances[cur][next]
            cur = next
        
    print('result =', result)

if __name__ == "__main__":
    main()
