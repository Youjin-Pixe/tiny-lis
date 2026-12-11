import bisect
import os


def lis_length(values):
    tails = []
    for value in values:
        pos = bisect.bisect_left(tails, value)
        if pos == len(tails):
            tails.append(value)
        else:
            tails[pos] = value
    return len(tails)


def solve_file(path):
    numbers = list(map(int, open(path).read().split()))
    if not numbers:
        return ""
    cursor = 1
    answers = []
    for _ in range(numbers[0]):
        size = numbers[cursor]
        chunk = numbers[cursor + 1 : cursor + size + 1]
        cursor += size + 1
        answers.append(str(lis_length(chunk)))
    return "\n".join(answers) + "\n"


os.makedirs("/output", exist_ok=True)
for name in os.listdir("/input"):
    if name.endswith(".in"):
        result = solve_file("/input/" + name)
        with open("/output/" + name[:-3] + ".out", "w") as fh:
            fh.write(result)
