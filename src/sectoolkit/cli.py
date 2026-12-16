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

    parser.parse_args(args)

if __name__ == "__main__":
    main()