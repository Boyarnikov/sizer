import argparse

from sizer.walker import scan_tree
from sizer.report import render_scan

def init_scan_parser(parser):
    def check_depth(s):
        amount = int(s)
        if amount < 0:
            raise ValueError("Amount should be >= 0 for depth or -1 for inf")
        return amount

    parser.add_argument("-r", "--root", default=".", metavar="PATH",
                        help='Путь до сканируемой папки')
    parser.add_argument("-ih", "--include_hidden", action="store_true", default=False, help="Учитывать спрятанные папки и файлы")
    parser.add_argument("-d", "--depth", default=-1, metavar="INT", type=check_depth, help="Грубина проверки. -1 для полной")

    return parser


def create_parser():
    parser = argparse.ArgumentParser(
        prog="Sizer",
        description="Программа-анализатор места на диске"
    )

    sub = parser.add_subparsers(dest="command", required=True)

    say = sub.add_parser("scan")
    init_scan_parser(say)

    return parser


def scan(root, include_hidden, depth):
    scan = scan_tree(root, depth=depth, include_hidden=include_hidden)
    print(render_scan(scan))


def main():
    parser = create_parser()
    args = parser.parse_args()

    if args.command == "scan":
        scan(args.root, args.include_hidden, args.depth)


if __name__ == "__main__":
    main()
