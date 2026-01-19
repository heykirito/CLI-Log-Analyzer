def print_stats(stats, top_n):
    print("\nLog Analysis Report")
    print("=" * 30)
    print("Total lines:", stats["total_lines"])
    print("Unique IPs:", stats["unique_ips"])
    print("Error lines:", stats["error_count"])

    print(f"\nTop {top_n} IPs:")
    for ip, count in stats["ip_counter"].most_common(top_n):
        print(f" {ip} -> {count}")
