#!/usr/bin/env python3
"""blood-transfuse: upgrade a Blood project to a newer compiler release."""

import argparse
import sys

__version__ = "0.1.0"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="blood-transfuse", description=__doc__)
    parser.add_argument("--version", action="version", version=f"blood-transfuse {__version__}")
    parser.parse_args(argv)
    parser.error("not implemented yet")


if __name__ == "__main__":
    sys.exit(main())
