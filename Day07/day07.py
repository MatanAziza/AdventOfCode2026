def get_coord(line: str, dic: dict[str, str]):
    if "between" in line:
        _, xandy = line.split("between ", 1)
        x, y = xandy.split(" and ")
        x_coord = get_coord(dic[x], dic)
        y_coord = get_coord(dic[y], dic)
        my_coord = ((x_coord[0] + y_coord[0])//2, (x_coord[1] + y_coord[1])//2)
        return my_coord
        print(my_coord)
    elif "from" in line:
        coord, x = line.split(" from ", 1)
        coord = coord[3:].split(',')
        coord = tuple(int(i) for i in coord)
        x_coord = get_coord(dic[x], dic)
        my_coord = (coord[0] + x_coord[0], coord[1] + x_coord[1])
        return my_coord
    elif "is at" in line:
        coords = line[6:].split(',')
        coord = tuple(int(i) for i in coords)
        return coord

def star_1():
    with open("input") as file:
        lines = file.read().splitlines()
        dic: dict[str, str] = dict()
        for line in lines:
            name, l = line.split(" ", 1)
            dic.update({name: l})
        dic_refs: dict[str, list[str]] = {}
        for line in lines:
            name, l = line.split(" ", 1)
            if "from" in l:
                sec = dic.get(l[l.index("from ")+5:],)

        print(get_coord(dic["X"], dic))

def resolve_others(name, dic, found):
    my_coord = found[name]
    for line in dic[name]:
        if "between" in line:
            _, xandy = line.split("between ", 1)
            x, y = xandy.split(" and ")
            x_coord = found.get(x, ())
            y_coord = found.get(y, ())
            if not x_coord and y_coord:
                x_coord = (2*my_coord[0]-y_coord[0], 2*my_coord[1]-y_coord[1])
                found.update({y: y_coord})
            elif not y_coord and x_coord:
                y_coord = (2*my_coord[0]-x_coord[0], 2*my_coord[1]-x_coord[1])
                found.update({y: y_coord})
        elif "from" in line:
            coords, z = line.split(" from ", 1)
            coords = coords[3:].split(',')
            coord: tuple[int, int] = (int(coords[0]), int(coords[1]))
            z_coord = found.get(z, ())
            if not z_coord:
                z_coord = (my_coord[0]-coord[0], my_coord[1]-coord[1])
                found.update({z: z_coord})
        elif "is lined with" in line:
            _, aandb = line.split("is lined with ", 1)
            a, b = aandb.split(" and ", 1)
            a_coord = found.get(a, ())
            b_coord = found.get(b, ())
            if not a_coord and b_coord:
                a_coord = (2*b_coord[0] - my_coord[0], 2*b_coord[1] - my_coord[1])
                found.update({a: a_coord})
            elif not b_coord and a_coord:
                b_coord = ((my_coord[0] + a_coord[0])//2, (my_coord[1] + a_coord[1])//2)
                found.update({b: b_coord})

def get_coord_2(name: str, dic: dict[str, list[str]],
                found: dict[str, tuple[int, int]], callers: set[str]):
    lines = dic[name]
    if found.get(name, ()):
        return found[name]
    my_coord = ()
    for line in lines:
        seens = [f" {seen} " in line or line.endswith(f" {seen}") for seen in callers]
        if any(seens):
            continue
        if "is at" in line:
            coords = line[6:].split(',')
            my_coord = (int(coords[0]), int(coords[1]))
            print(f"{name} is at, {my_coord=}")
            found.update({name: my_coord})
            resolve_others(name, dic, found)
        elif "between" in line:
            _, xandy = line.split("between ", 1)
            x, y = xandy.split(" and ")
            x_coord = found.get(x, ())
            if not x_coord:
                x_coord = get_coord_2(x, dic, found, callers.union({x}))
            y_coord = found.get(y, ())
            if not y_coord:
                y_coord = get_coord_2(y, dic, found, callers.union({y}))
            if not x_coord or not y_coord:
                continue
            my_coord = ((x_coord[0] + y_coord[0])//2, (x_coord[1] + y_coord[1])//2)
            found.update({name: my_coord})
            resolve_others(name, dic, found)
        elif "from" in line:
            coords, z = line.split(" from ", 1)
            coords = coords[3:].split(',')
            coord: tuple[int, int] = (int(coords[0]), int(coords[1]))
            z_coord = found.get(z, ())
            if not z_coord:
                z_coord = get_coord_2(z, dic, found, callers.union({z}))
            if not z_coord:
                continue
            my_coord = (coord[0] + z_coord[0], coord[1] + z_coord[1])
            found.update({name: my_coord})
            resolve_others(name, dic, found)
        elif "is lined with" in line:
            _, aandb = line.split("is lined with ", 1)
            a, b = aandb.split(" and ", 1)
            a_coord = found.get(a, ())
            if not a_coord:
                a_coord = get_coord_2(a, dic, found, callers.union({a}))
            b_coord = found.get(b, ())
            if not b_coord:
                b_coord = get_coord_2(b, dic, found, callers.union({b}))
            if not a_coord or not b_coord:
                continue
            my_coord = (2*b_coord[0] - a_coord[0], 2*b_coord[1] - a_coord[1])
            found.update({name: my_coord})
            resolve_others(name, dic, found)
        return my_coord

def star_2():
    with open("input") as file:
        lines = file.read().splitlines()
        dic_refs: dict[str, list[str]] = {}
        for line in lines:
            name, l = line.split(" ", 1)
            if "from" in l:
                coord, x = l.split(" from ", 1)
                coord = coord[3:].split(',')
                coord = tuple(int(i) for i in coord)
                s_v = dic_refs.get(x, [])
                dic_refs.update({x: s_v+[f"is {-coord[0]},{-coord[1]} from {name}"]})
            elif "between" in l:
                _, xandy = line.split("between ", 1)
                a, c = xandy.split(" and ")
                a_v = dic_refs.get(a, [])
                c_v = dic_refs.get(c, [])
                dic_refs.update({a: a_v+[f"is lined with {c} and {name}"]})
                dic_refs.update({c: c_v+[f"is lined with {a} and {name}"]})
            f_v = dic_refs.get(name, [])
            dic_refs.update({name: f_v+[l]})
        for k, v in dic_refs.items():

            dic_refs.update({k: sorted(v, key=lambda s: "is at" in s, reverse=True)})
        get_coord_2("X", dic_refs, {}, {"X"})


star_2()
