import z3

s = z3.Solver()
pts = {}

def get_pt(name: str):
    if name not in pts:
        pts[name] = z3.Reals(f"{name}_x {name}_y")
    return pts[name]

with open("day7/inp.txt") as f:
    for line in f:
        match line.split():
            case [name, "is", "at", coords]:
                x, y = map(int, coords.split(","))
                px, py = get_pt(name)
                s.add(px == x, py == y)

            case [name, "is", "between", a, "and", b]:
                mx, my = get_pt(name)
                ax, ay = get_pt(a)
                bx, by = get_pt(b)
                s.add(2 * mx == ax + bx, 2 * my == ay + by)

            case [name, "is", delta, "from", a]:
                dx, dy = map(int, delta.split(","))
                nx, ny = get_pt(name)
                ax, ay = get_pt(a)
                s.add(nx == ax + dx, ny == ay + dy)

assert s.check() == z3.sat
m = s.model()
xx, xy = get_pt("X")
print(f"{m[xx]},{m[xy]}")
