F = "save.txt"


def win(b):
    l = [
        [b[0][0], b[0][1], b[0][2]],
        [b[1][0], b[1][1], b[1][2]],
        [b[2][0], b[2][1], b[2][2]],
        [b[0][0], b[1][0], b[2][0]],
        [b[0][1], b[1][1], b[2][1]],
        [b[0][2], b[1][2], b[2][2]],
        [b[0][0], b[1][1], b[2][2]],
        [b[0][2], b[1][1], b[2][0]],
    ]
    for x in l:
        if x[0] == x[1] == x[2] and x[0] != ".":
            return x[0]
    return None


def show(b):
    print()
    for r in b:
        print(" ".join(r))
    print()


def save(b, t):
    with open(F, "w", encoding="utf-8") as f:
        for r in b:
            f.write("".join(r) + "\n")
        f.write(t + "\n")


def load():
    try:
        with open(F, encoding="utf-8") as f:
            l = f.read().split()
    except FileNotFoundError:
        print("Сохранение не найдено")
        return None

    if len(l) != 4:
        print("Сохранение повреждено")
        return None

    b = []
    for r in l[:3]:
        if len(r) != 3:
            print("Сохранение повреждено")
            return None
        for c in r:
            if c not in "XO.":
                print("Сохранение повреждено")
                return None
        b.append(list(r))

    t = l[3]
    x = 0
    o = 0
    for r in b:
        for c in r:
            if c == "X":
                x += 1
            elif c == "O":
                o += 1

    if x == o:
        n = "X"
    elif x == o + 1:
        n = "O"
    else:
        print("Сохранение повреждено")
        return None

    if t != n:
        print("Сохранение повреждено")
        return None

    if x + o == 9 or win(b) is not None:
        print("Сохранение повреждено")
        return None

    return b, t


def new():
    return [list("..."), list("..."), list("...")], "X"


def play(b, t):
    while True:
        show(b)
        if win(b) is not None:
            print("Победили", win(b))
            return
        if "." not in "".join("".join(r) for r in b):
            print("Ничья")
            return
        print("Ходят", t)
        s = input("Клетка (строка и столбец) или s для сохранения и выхода: ").strip().lower()
        if s == "s":
            save(b, t)
            print("Партия сохранена")
            return
        p = s.split()
        if len(p) != 2 or not p[0].isdigit() or not p[1].isdigit():
            print("Введите два числа от 1 до 3")
            continue
        i = int(p[0]) - 1
        j = int(p[1]) - 1
        if i < 0 or i > 2 or j < 0 or j > 2:
            print("Введите два числа от 1 до 3")
            continue
        if b[i][j] != ".":
            print("Клетка занята")
            continue
        b[i][j] = t
        if t == "X":
            t = "O"
        else:
            t = "X"


def main():
    while True:
        print("1 - новая партия")
        print("2 - продолжить")
        print("0 - выход")
        s = input("Выбор: ").strip()
        if s == "1":
            b, t = new()
            play(b, t)
        elif s == "2":
            r = load()
            if r is None:
                continue
            b, t = r
            play(b, t)
        elif s == "0":
            break


main()
