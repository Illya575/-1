import time

def climb_recursive(n: int) -> int:
    if n <= 1:
        return 1
    return climb_recursive(n - 1) + climb_recursive(n - 2)


def climb_iterative(n: int) -> int:
    if n <= 1:
        return 1

    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, a + b

    return b


def test(n):
    start = time.time()
    r1 = climb_recursive(n)
    t1 = time.time() - start

    start = time.time()
    r2 = climb_iterative(n)
    t2 = time.time() - start

    print(f"n={n}")
    print("recursive:", r1, "time:", t1)
    print("iterative:", r2, "time:", t2)


for n in [10, 20, 30]:
    test(n)
