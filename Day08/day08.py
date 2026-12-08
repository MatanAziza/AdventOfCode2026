from math import isqrt

def get_char(i, seed):
    while i >= len(seed):
        x = i - len(seed)
        n = (isqrt(8 * x + 1) + 1) // 2
        offset = x - n * (n - 1) // 2
        i = 2 * n - 2 - offset
    return seed[i]

def calc(values, mode):
    seed = values[0].split(": ")[1]
    pass_start = int(values[1].split(": ")[1])
    pass_len = int(values[2].split(": ")[1])

    if mode == 2:
        pass_start += 100000000000000

    password = ""
    for i in range(pass_start - 1, pass_start + pass_len - 1):
        password += get_char(i, seed)
    return password

if __name__ == "__main__":
    with open("input") as f:
        values = [x.strip("\r\n") for x in f.readlines()]
        print(calc(values, 1))
        print(calc(values, 2))
