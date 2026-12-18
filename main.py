# Для --values используйте type=int, nargs="+".
# Флаг --by-value задаётся через action="store_true".
# Параметр --by-value доступен как args.by_value.
from cli import build_parser
from sorting import quick


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()

def handle_cen(args):
    b = []
    for i in range(len(args.values)):
        value = args.values[i]
        distance = abs(value - args.center)
        b.append((distance, i))
    quick(b)
    selected = []
    for i in range(args.count):
        selected.append(b[i][1])
    print_list(selected)

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not 1 <= args.count <= len(args.values):
        raise ValueError("--count должен быть от 1 до длины списка")
    handle_cen(args)


if __name__ == "__main__":
    main()