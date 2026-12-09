def check_cell(value, y, x, lines):
    l = x>0 and lines[y][x-1] in ["F", "L", "-"]
    u = y>0 and lines[y-1][x] in ["F", "7", "|"]
    r = x<len(lines[y])-1 and lines[y][x+1] in ["7", "J", "-"]
    d = y<len(lines)-1 and lines[y+1][x] in ["J", "L", "|"]
    ll = x>0 and lines[y][x-1] in [".", "F", "L", "-"]
    uu = y>0 and lines[y-1][x] in [".", "F", "7", "|"]
    rr = x<len(lines[y])-1 and lines[y][x+1] in [".", "7", "J", "-"]
    dd = y<len(lines)-1 and lines[y+1][x] in [".", "J", "L", "|"]
    match value:
        case "F":
            return (r and d) or (not ll and not uu)
        case "7":
            return (l and d) or (not rr and not uu)
        case "L":
            return (r and u) or (not ll and not dd)
        case "J":
            return (l and u) or (not rr and not dd)
        case "-":
            return (r and l) or (not dd and not uu)
        case "|":
            return (u and d) or (not rr and not ll)


def fill_mb(lines: list[list[str]]):
    while True:
        new = 0
        for y in range(len(lines)):
            for x in range(len(lines[y])):
                if lines[y][x] != ".":
                    continue
                for value in ["F", "L", "J", "7", "-", "|"]:
                    if check_cell(value, y, x, lines):
                        lines[y][x] = value
                        new += 1
                        break
        if new == 0:
            break
    counter = 0
    bv = {"|": 2, "-": 3, "F": 5, "L": 11, "7": 7, "J": 13}
    for y in range(len(lines)):
        for x in range(len(lines[y])):
            if lines[y][x] in ["#", "."]:
                continue
            counter += bv[lines[y][x]] * (1 + y + 1000*x)
    print(counter)



if __name__ == "__main__":
    with open("input") as f:
        lines = [x.strip("\r\n") for x in f.read().splitlines()]
        lines = [[c for c in line] for line in lines]
        fill_mb(lines)
