from collections import Counter

def parse_log_file(filepath):
    total_lines = 0
    error_count = 0
    ip_counter = Counter()

    try:
        with open(filepath, "r") as file:
            for line in file:
                total_lines += 1

                parts = line.split()
                if not parts:
                    continue

                ip = parts[0]
                ip_counter[ip] += 1

                for p in parts:
                    if p.isdigit() and len(p) == 3:
                        status = int(p)
                        if status >= 400:
                            error_count += 1
                        break
    except FileNotFoundError:
        print("File not found", filepath)
        exit(1)

    return {
        "total_lines": total_lines,
        "unique_ips": len(ip_counter),
        "error_count":error_count,
        "ip_counter":ip_counter,
    }
