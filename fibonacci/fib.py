lim = 500


def fib(x, y):
    print(y)
    m = x + y
    if lim <= m:
        return

    fib(y, m)


if __name__ == "__main__":
    fib(0, 1)
