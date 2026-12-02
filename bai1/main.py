def solve(n, k, a):
    seen = {}
    for j in range(len(a)):
        x = a[j]
        i = (k - x)
        if i in seen:
            return f"{seen[i]} {j}"
        if x not in seen:
            seen[x] = j
    return "-1"


def main():
    with open("input.txt", "r") as f:
        data = f.read().split()

    n, k = int(data[0]), int(data[1])
    a = []
    for i in range(n):
        a.append(int(data[2 + i]))

    with open("output.txt", "w") as f:
        f.write(solve(n, k, a) + "\n")


if __name__ == "__main__":
    main()