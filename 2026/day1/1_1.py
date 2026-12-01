import sys
import collections
import functools
import operator

def main():

    fname = sys.argv[1]
    ids = collections.defaultdict(int)

    with open(fname) as f:
        for line in f:
            id = int(line.rstrip('\n'))
            ids[id] += 1

    top_ids = [x[0] for x in sorted(ids.items(), key = lambda i: i[1], reverse = True)[:3]]

    print(top_ids)

    print('result = ', functools.reduce(operator.mul, top_ids))

if __name__ == "__main__":
    main()