import argparse


def build_parser():
    parser = argparse.ArgumentParser(
        prog="Ближайшие к центру",
        allow_abbrev=False
    )

    parser.add_argument("--values", type=int, nargs="+", required=True)
    parser.add_argument("--center", type=int, default=0)
    parser.add_argument("--count", type=int, required=True)

    return parser