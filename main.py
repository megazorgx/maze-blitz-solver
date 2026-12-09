import os


def solve() -> None:
    names = os.listdir("/input")
    stem = names[0][:-3]
    with open("/input/" + names[0], "rb") as f:
        lines = f.read().split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        r_s, c_s = lines[idx].split()
        rows, cols = int(r_s), int(c_s)
        idx += 1
        open_mask = 0
        start = exit_bit = 0
        table = bytes(48 if i == 35 else 49 for i in range(256))
        for r in range(rows):
            row = lines[idx][:cols]
            idx += 1
            open_mask |= int(row.translate(table)[::-1], 2) << (r * cols)
            s_pos = row.find(83)
            if s_pos >= 0:
                start = 1 << (r * cols + s_pos)
            e_pos = row.find(69)
            if e_pos >= 0:
                exit_bit = 1 << (r * cols + e_pos)
        if start == exit_bit:
            out.append("0")
            continue
        not_left = 0
        not_right = 0
        for r in range(rows):
            base = r * cols
            not_left |= ((1 << (cols - 1)) - 1) << (base + 1) if cols > 1 else 0
            not_right |= ((1 << (cols - 1)) - 1) << base if cols > 1 else 0
        visited = start
        frontier = start
        dist = 0
        answer = -1
        while frontier:
            dist += 1
            nxt = (
                ((frontier & not_right) << 1)
                | ((frontier & not_left) >> 1)
                | (frontier << cols)
                | (frontier >> cols)
            ) & open_mask & ~visited
            if nxt & exit_bit:
                answer = dist
                break
            visited |= nxt
            frontier = nxt
        out.append(str(answer))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(out) + "\n")


solve()
