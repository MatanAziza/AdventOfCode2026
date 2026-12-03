def detect_square(lines, h: int, l: int):
    limit = max(h, l)
    counter = 0
    for i in range(1, len(lines) - limit):
        if (lines[h][l] == '#' and
            lines[h][l+i] == '#' and
            lines[h+i][l] == '#' and
                lines[h+i][l+i] == '#'):
            counter += 1
    return counter

def detect_square_advanced(lines, h: int, l: int):
    counter = 0
    for r in range(1, len(lines[0])-l):
        for d in range(len(lines)-r-h):
            if (h+d+r>len(lines) or l-d < 0):
                continue
            if (lines[h][l] == '#' and lines[h+d][l+r] == '#' and
                lines[h+d+r][l+r-d] == '#' and lines[h+r][l-d] == '#'):
                counter += 1
    return counter

def star(star: int):
    with open("day03.txt") as file:
        lines = file.read().split('\n')[:-1]
        counter = 0
        for h in range(len(lines)):
            for l in range(len(lines[0])):
                if star == 1:
                    counter += detect_square(lines, h, l)
                else:
                    counter += detect_square_advanced(lines, h, l)
        print(counter)

if __name__ == "__main__":
    star(1)
    star(2)
