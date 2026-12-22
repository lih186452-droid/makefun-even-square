import os


def solve(data):
    # The final ASCII digit determines parity even with a leading minus.
    return sum(int(x) ** 2 for x in data.split() if x[-1] in b"02468")


if __name__ == "__main__":
    inputs = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outputs = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name, = (item for item in os.listdir(inputs) if item.endswith(".in"))
    with open(os.path.join(inputs, name), "rb") as source:
        answer = solve(source.read())
    with open(os.path.join(outputs, name.removesuffix(".in") + ".out"), "wb") as target:
        target.write(f"{answer}\n".encode())
