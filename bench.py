import os
import random
import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path
from statistics import median
from time import perf_counter


def baseline(data):
    return sum(int(x) ** 2 for x in data.split() if int(x) % 2 == 0)


def parity(data):
    return sum(int(x) ** 2 for x in data.split() if x[-1] in b"02468")


def cached(data):
    squares = {}
    total = 0
    for x in data.split():
        if x[-1] in b"02468":
            if x not in squares:
                squares[x] = int(x) ** 2
            total += squares[x]
    return total


def line(values):
    return (" ".join(map(str, values)) + "\n").encode()


def cases():
    rng = random.Random(778)
    rand = rng.randint

    def number(lo, hi, odd=False):
        size = rand(lo, hi)
        n = rng.randrange(10 ** (size - 1), 10 ** size)
        if odd:
            n |= 1
        return rng.choice((-n, n))

    yield "example1", b"1 2 3 4\n", 20
    yield "example2", b"3 5 7\n", 0
    yield "example3", b"-2 0 5 10\n", 104
    yield "practice", line([9223372036854775807, -9223372036854775808,
                            18446744073709551616, 2**53 + 1, 2**53 + 2,
                            10**60 - 2, -(10**150 - 4), 10**92 + 1]), None
    yield "odd", line(number(100, 1000, True) if i % 250 == 0 else
                      number(1, 10, True) for i in range(250000)), 0
    yield "medium", line(number(16, 30) for _ in range(100000)), None
    sparse = {i: -2 * i - 2 for i in range(0, 200000, 25000)}
    sparse[199999] = 10**1000 - 2
    yield "nine", line(sparse[i] if i in sparse else number(1, 9, True)
                       for i in range(200000)), None
    yield "giants", line(number(100, 1000) for _ in range(4000)), None
    pool = [rand(-999999, 999999) for _ in range(50000)]
    yield "small", line(0 if rand(1, 20) == 1 else rng.choice(pool)
                        for _ in range(500000)), None
    edges = [sign * (2**k + delta) for k in (31, 32, 53, 62, 63, 64, 127, 128)
             for sign in (-1, 1) for delta in range(-2, 3)]
    yield "boundaries", line(rng.choice(edges) if i % 4 else number(17, 20)
                             for i in range(100000)), None
    sizes = [(1, 9)] * 85 + [(10, 40)] * 14 + [(100, 1000)]
    yield "mixed", line(number(*rng.choice(sizes)) for _ in range(200000)), None
    yield "negative", line(-abs(number(1, 10)) for _ in range(250000)), None
    yield "single", line([-(10**1000 - 2)]), (10**1000 - 2)**2
    yield "zero", b"-7 0 5\n", 0
    pool = rng.sample(range(-999999, 1000000), 30)
    yield "repeats", line(rng.choice(pool) for _ in range(200000)), None
    yield "tiny", line(rand(-25, 25) for _ in range(2000)), None
    yield "distinct", line(range(500000)), None
    yield "maxdigits", line(10**1000 - 2*i for i in range(1, 4001)), None
    yield "whitespace", b" -6\t0  3\r\n8", 100


def measure(fn, expected):
    times = []
    for i in range(6):
        start = perf_counter()
        result = fn()
        elapsed = perf_counter() - start
        if result != expected:
            raise AssertionError((result, expected))
        if i:
            times.append(elapsed * 1000)
    return median(times)


@contextmanager
def process(data):
    with tempfile.TemporaryDirectory() as tmp:
        inputs = Path(tmp) / "inputs"
        outputs = Path(tmp) / "outputs"
        inputs.mkdir()
        outputs.mkdir()
        (inputs / "test.42.in").write_bytes(data)
        env = dict(os.environ, MAKEFUN_INPUT_DIR=str(inputs),
                   MAKEFUN_OUTPUT_DIR=str(outputs))

        def run():
            target = outputs / "test.42.out"
            target.unlink(missing_ok=True)
            subprocess.run(["python3", "-P", "-s", "main.py"], env=env,
                           stdin=subprocess.DEVNULL, check=True)
            return target.read_bytes()

        yield run


if __name__ == "__main__":
    print("case           count   base ms parity ms cache ms process ms")
    for name, data, known in cases():
        count = len(data.split())
        assert count <= 500000 and len(data) <= 5000000
        expected = baseline(data)
        assert known is None or known == expected
        times = [measure(lambda: fn(data), expected)
                 for fn in (baseline, parity, cached)]
        with process(data) as run:
            times.append(measure(run, f"{expected}\n".encode()))
        print(f"{name:13} {count:7}", *(f"{t:9.2f}" for t in times), flush=True)
