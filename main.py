import argparse

from parser import parse_log_file
from stats import print_stats


def main():
    arg_parser = argparse.ArgumentParser(description="Log Analyzer Tool")
    arg_parser.add_argument("--file", required=True, help="Path to log file")
    arg_parser.add_argument("--top", type=int, default=5, help="Top 5 frequent IPs")

    args = arg_parser.parse_args()
    stats = parse_log_file(args.file)
    print_stats(stats, args.top)



if __name__ == "__main__":
    main()
