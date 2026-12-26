# Log Analyzer: counts errors per server

LOG_FILE = "sample.log"
THRESHOLD = 3  # alert at this many errors or more

error_count = {}

try:
    with open(LOG_FILE) as file:
        for line in file:
            parts = line.split()
            if len(parts) < 4:  # skip empty or very short lines
                continue

            level = parts[2]
            server = parts[3]

            if level == "ERROR":
                error_count[server] = error_count.get(server, 0) + 1
except FileNotFoundError:
    print("Could not find", LOG_FILE)
    raise SystemExit(1)

print("=== LOG REPORT ===")
for server, count in error_count.items():
    print(server, "had", count, "errors")
    if count >= THRESHOLD:
        print("  ALERT:", server, "needs attention!")
