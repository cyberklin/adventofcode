import sys
import collections

def is_enough(prefix, suffix):
    result = True
    for i in range(0, len(suffix)):
        if suffix[i] != '?' and prefix[i % len(prefix)] != suffix[i]:
            result = False
            break

    return result

def get_instructions(barcode):

    q = collections.deque()
    q.appendleft(('', barcode))

    while len(q):
        prefix, suffix = q.popleft()
        if prefix and is_enough(prefix, suffix):
            result = prefix
            break
        else:
            if suffix[0] == '?':
                next_symbols = ['r','o','y','g','b','v']
            else:
                next_symbols = [suffix[0]]
            for sym in next_symbols:
                q.append((prefix + sym, suffix[1:]))

    return result

def main():

    fname = sys.argv[1]
    result = 0

    with open(fname) as f:
        for line in f:
            barcode = line.rstrip('\n')
            cmd = get_instructions(barcode)
            result += len(cmd)

    print('result = ', result)

if __name__ == "__main__":
    main()
