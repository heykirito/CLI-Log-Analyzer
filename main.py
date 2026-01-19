import argparse

from parser import parse_log_file
from stats import print_stats


def main():
    parser = argparse.ArguementParser(description="Log Analyzer Tool")
    parser.add_argument("--file", required=True, help="Path to log file")
    parser.add_argument("--top", type=int, default=5, help="Top 5 frequent IPs")

    args = parser.parse_args()
    stats = parse_;parse_log_file(args.file)
    print_stats(stats, args.top)



if __name__ == "__main__":
    main()
