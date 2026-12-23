import sys


def main() -> None:
    total = 0
    for token in sys.stdin.buffer.read().split():
        n = int(token)
        if n % 2 == 0:
            total += n * n
    print(total)


if __name__ == "__main__":
    main()
