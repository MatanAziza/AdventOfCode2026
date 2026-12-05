def star_1():
    with open("input") as file:
        ops = file.read()
        nexts = "oygbvr"
        counter = 0
        for op in ops[:-1]:
            index = nexts.index(op) + 1
            counter += index
            nexts = nexts[index:] + nexts[:index]
        print(counter)

def star_2():
    with open("input") as file:
        ops = list(file.read()[:-1])
        nexts = "oygbvr"
        counter = 0
        ops.sort(key=lambda op: nexts.index(op), reverse=True)
        for op in ops:
            index = nexts.index(op) + 1
            counter += index
            nexts = nexts[index:] + nexts[:index]
        print(counter)

if __name__ == "__main__":
    star_1()
    star_2()
