def graph_create(lines: list[str]):
    graph : dict[str, set[str]] = {}
    for line in lines:
        k, v = line.split('-')
        vs = set(v.split(','))
        old_v = graph.get(k, set())
        vs = vs.union(old_v)
        graph.update({k: vs})
        for v in vs:
            old_v = graph.get(v, set())
            old_v = old_v.union({k})
            graph.update({v: old_v})
    return graph

def create_cadre(graph: dict[str, set[str]]):
    next_node = next(iter([k for k, v in graph.items() if len(v) == 2]))
    sides: list[list[str]] = []
    explored: set[str] = set()
    for _ in range(4):
        side: list[str] = []
        side.append(next_node)
        explored.add(next_node)
        while True:
            next_nodes = [k for k in graph.get(next_node) if len(graph.get(k)) in [2, 3] and k not in explored]
            if not next_nodes:
                break
            next_node = next(iter(next_nodes))
            side.append(next_node)
            explored.add(next_node)
            if len(graph.get(next_node, {})) == 2:
                break
        sides.append(side)
    cadre : list[list[str]] = []
    for h in range(len(sides[1])):
        line: list[str] = []
        for w in range(len(sides[0])):
            line.append('')
        cadre.append(line)
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    y, x = 0, 0
    for i in range(4):
        for c in sides[i]:
            cadre[y][x] = c
            y += dirs[i][0]
            x += dirs[i][1]
            if not (0 <= x < len(sides[0])):
                x -= dirs[i][1]
            if not (0 <= y < len(sides[1])):
                y -= dirs[i][0]
    return cadre

def fill_cadre(cadre: list[list[str]], graph: dict[str, set[str]]):
    for h, line in enumerate(cadre[:-2]):
        for w, node in enumerate(line[1:-1]):
            ud = [n for n in graph.get(node) if n not in line]
            if h>0 and cadre[h-1][w+1] in ud:
                    ud.remove(cadre[h-1][w+1])
            cadre[h+1][w+1] = ud[0]
    return cadre

def get_coord(cadre: list[list[str]], key: str):
    for h in range(len(cadre)):
        for w in range(len(cadre[0])):
            if cadre[h][w] == key:
                print(60 - h, w+26)
                return

def star_1():
    graph : dict[str, set[str]]
    with open("input") as file:
        lines = file.read().splitlines()
        graph = graph_create(lines)
    cadre = create_cadre(graph)
    cadre = fill_cadre(cadre, graph)
    midy, midx = len(cadre)//2, len(cadre[0])//2
    print(cadre[midy][midx])

def star_2():
    graph : dict[str, set[str]]
    with open("input") as file:
        lines = file.read().splitlines()
        graph = graph_create(lines)
    cadre = create_cadre(graph)
    cadre = fill_cadre(cadre, graph)
    get_coord(cadre, '1')
    get_coord(cadre, '2')
    get_coord(cadre, '3')
    get_coord(cadre, '2026')


star_1()
star_2()
