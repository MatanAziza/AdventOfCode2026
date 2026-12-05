def check_chars(ops, line):
    line = "".join(line.split('?'))
    for c in line:
        if ops.count(c) == 0:
            return False
    return True

def min_print(line: str):
    nb = len(line)
    for n in range(1, len(line))[::-1]:
        chunks = [line[i:i+n] for i in range(0, len(line), n)]
        ops = ["?"]*n
        ok = True
        for chunk in chunks:
            for c in range(len(chunk)):
                if chunk[c] != '?':
                    if ops[c] != chunk[c] and ops[c] != '?':
                        ok = False
                        break
                    ops[c] = chunk[c]
            if not ok:
                break
        if ok and check_chars(ops, line):
           nb = n
    return nb

def star_1():
    with open("input") as file:
        lines = file.read().split('\n')[:-1]
        counter = 0
        for line in lines:
            counter += min_print(line)
        print(counter)

def star_2():
    with open("input") as file:
        lines = file.read().split('\n')[:-1]
        line = "".join(lines)
        print(min_print(line))

if __name__ == "__main__":
    star_1()
    star_2()
