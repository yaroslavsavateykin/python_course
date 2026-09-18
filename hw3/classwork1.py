def gen1(N: int):
    if N == 0:
        return [""]

    result = []
    for i in range(N):
        left = gen1(i)
        for el in left:
            for el_r in gen1(N - i - 1):
                result.append("(" + el + ")" + el_r)
    return result


def gen2(N: int):
    if N == 0:
        return [""]

    for i in range(N):
        left = gen1(i)
        for el in left:
            for el_r in gen1(N - i - 1):
                yield "(" + el + ")" + el_r


def main():
    N = 4

    g = gen2(N)
    for i in g:
        print(i)
    # next(g)


if __name__ == "__main__":
    main()
