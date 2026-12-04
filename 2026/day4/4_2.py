import sys
import collections

def get_instructions(barcode):

    result = barcode
    for i in range(1, len(barcode)):
        cmd, rest = barcode[:i], barcode[i:]
        found = True
        for j in range(0, len(rest)):
            j_cmd = j % len(cmd)
            if rest[j] != '?' and cmd[j_cmd] != rest[j]:
                if cmd[j_cmd] == '?':
                    cmd = cmd[:j_cmd] + rest[j] + cmd[j_cmd + 1:]
                else:
                    found = False
                    break
                
        if found == True:
            result = cmd
            break
    
    return result

def main():

    fname = sys.argv[1]
    result = 0

    barcode = ''
    with open(fname) as f:
        for line in f:
            barcode += line.rstrip('\n')

    cmd = get_instructions(barcode)
    result += len(cmd)

    print('result = ', result)

if __name__ == "__main__":
    main()
