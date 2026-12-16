import argparse

def main(args=None):
    parser = argparse.ArgumentParser(
        prog ="sectoolkit",
        description ="Python Security Tool Kit CLI"
    )
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0"

    )

    subparsers =parser.add_subparsers(
        dest="command",
    )
    http_parser = subparsers.add_parser(
        "http",
    )
    http_parser.add_argument(
        "--target",
        required=True,
        help="URL to scan"
    )
    argv = parser.parse_args(args)
    if argv.command == "http":
        print(argv.target)
    else:
        parser.print_help()



if __name__ == "__main__":
    main()
    