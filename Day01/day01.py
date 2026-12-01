def star_1():
    with open("day01.txt") as file:
        numbers = [int(nbr) for nbr in file.read().split('\n')]
        s_n = list(set(numbers))
        s_n.sort(key=lambda number: numbers.count(number), reverse=True)
        print(s_n[0] * s_n[1] * s_n[2])
        
def star_2():
    with open("day01.txt") as file:
        numbers = [int(nbr) for nbr in file.read().split('\n')]
        s_n = list(set(numbers))
        s_n.sort(key=lambda number: numbers.count(number), reverse=False)
        print(s_n[0] * s_n[1] * s_n[2])

if __name__ == "__main__":
    star_1()
    star_2()
