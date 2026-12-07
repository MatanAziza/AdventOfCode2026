def matrixes(indexes: dict[str, int], equations):
    mx, my, vx, vy = [], [], [], []
    for i in range(len(equations)):
        line_x = [0]*(len(indexes))
        line_y = [0]*(len(indexes))
        equation = equations[i]
        if not equation[1]:
            a_i, c = indexes[equation[0]], equation[3]
            line_x[a_i] = 1
            line_y[a_i] = 1
            vx.append(c[0])
            vy.append(c[1])
        elif not equation[2]:
            a_i, b_i, c = indexes[equation[0]], indexes[equation[1]], equation[3]
            line_x[a_i] = 1
            line_y[a_i] = 1
            line_x[b_i] = -1
            line_y[b_i] = -1
            vx.append(c[0])
            vy.append(c[1])
        else:
            a_i, b_i, c_i = indexes[equation[0]], indexes[equation[1]], indexes[equation[2]]
            line_x[a_i] = 1
            line_y[a_i] = 1
            line_x[b_i] = -2
            line_y[b_i] = -2
            line_x[c_i] = 1
            line_y[c_i] = 1
            vx.append(0)
            vy.append(0)
        mx.append(line_x)
        my.append(line_y)
    return (mx, my, vx, vy)

def star(to_find):
    with open("input") as file:
        lines = file.read().splitlines()
        dic_refs = {}
        found = {}
        c = 0
        indexes = {}
        equations = []
        for line in lines:
            name, l = line.split(" ", 1)
            f_v = dic_refs.get(name, [])
            if "between" in l:
                _, xandy = l.split("between ", 1)
                x, y = xandy.split(" and ")
                if indexes.get(name, None) == None:
                    indexes.update({name: c})
                    c += 1
                if indexes.get(x, None) == None:
                    indexes.update({x: c})
                    c += 1
                if indexes.get(y, None) == None:
                    indexes.update({y: c})
                    c += 1
                dic_refs.update({name: f_v+[(x, y)]})
                equations.append((x, name, y, (0, 0)))
            elif "from" in l:
                coords, z = l.split(" from ", 1)
                coords = coords[3:].split(',')
                coord: tuple[int, int] = (int(coords[0]), int(coords[1]))
                if indexes.get(name, None) == None:
                    indexes.update({name: c})
                    c += 1
                if indexes.get(z, None) == None:
                    indexes.update({z: c})
                    c += 1
                dic_refs.update({name: f_v+[(z, coord)]})
                equations.append((name, z, None, coord))
            elif "is at" in l:
                coords = l[6:].split(',')
                my_coords = (int(coords[0]), int(coords[1]))
                if indexes.get(name, None) == None:
                    indexes.update({name: c})
                    c += 1
                equations.append( (name, None, None, my_coords) )
                found.update({name: my_coords})
        mx, my, vx, vy = matrixes(indexes, equations)
        import numpy as np
        a = np.array(mx)
        b = np.array(vx)
        a_x = np.linalg.lstsq(a, b)[0]
        a = np.array(my)
        b = np.array(vy)
        a_y = np.linalg.lstsq(a, b)[0]
        x_i = indexes[to_find]
        print(to_find, "coordinates are", round(a_x[x_i]), round(a_y[x_i]))

star("SHOVEL")
star("X")
