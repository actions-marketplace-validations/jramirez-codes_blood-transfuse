#!/usr/bin/env python3
"""transfuse: upgrade a Blood project to a newer compiler release."""

import argparse
import sys

__version__ = "0.1.0"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="transfuse", description=__doc__)
    parser.add_argument("--version", action="version", version=f"transfuse {__version__}")
    parser.parse_args(argv)
    parser.error("not implemented yet")


if __name__ == "__main__":
    sys.exit(main())
