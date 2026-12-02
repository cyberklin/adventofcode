import sys
import collections

def main():

    fname = sys.argv[1]
    PATTERN = 'roygbv'
    commands = collections.defaultdict(int)

    with open(fname) as f:
        line = f.readline().rstrip('\n')
        for c in line:
            commands[c] += 1

    result = 0 
    tax = 0 # amount we need to "pay" to get to the next command  
    for i in range(0, len(PATTERN)):      
        c = PATTERN[-i]
        if commands[c]:
            result += commands[c] * len(PATTERN) - tax
            tax = 1
        else:
            tax += 1        

    print('result =', result)

if __name__ == "__main__":
    main()
