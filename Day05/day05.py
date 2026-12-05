def rec(nb: int, buttons: list[str], all: set[str]):
    if nb == 0:
        all.add('0')
        return True
    new = []
    for button in buttons:
        for value in all:
            result = ''
            if button.startswith('*'):
                op = int(button[1:])
                result = str(int(value) * op)
            elif button.startswith('/'):
                op = int(button[1:])
                result = str(int(value) // op)
            elif button == 'oct':
                result = str(oct(int(value)))[2:]
            elif button == 'bksp':
                if len(value) == 1:
                    result = "0"
                else:
                    result = value[:-1]
            elif '->' in button:
                switch = button.split('->')
                result = value.replace(switch[0], switch[1])
            else:
                if value == '0':
                    result = button
                else:
                    result = value+button
            if len(result) < 5:
                new.append(result)
    if set(new) == all:
        return False
    all.update(new)
    return True

def star_1(input):
    buttons = [b.strip('[]') for b in input.split()]
    results = set()
    i = 0
    while True:
        if not rec(i, buttons, results):
            break;
        i += 1
        if i > 3:
            break
    numbers = [int(nb) for nb in results]
    print(sum(numbers))

def star_2(input):
    buttons = [b.strip('[]') for b in input.split()]
    results = set()
    i = 0
    while True:
        if not rec(i, buttons, results):
            break;
        i += 1
    numbers = [int(nb) for nb in results]
    print(sum(numbers))
if __name__ == "__main__":
    star_1("[6] [bksp] [*8] [9] [1->9] [0->4] [/3] [*9] [oct]")
    star_2("[6] [bksp] [*8] [9] [1->9] [0->4] [/3] [*9] [oct]")
