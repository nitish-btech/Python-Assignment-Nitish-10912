# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 4
# Question Number: 4.1

import csv
import os
import random
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FOLDER = os.path.join(BASE_DIR, "sample_logs")
REPORT_FILE = os.path.join(BASE_DIR, "log_report.txt")
ERROR_CSV = os.path.join(BASE_DIR, "error_summary.csv")
HOURLY_CSV = os.path.join(BASE_DIR, "hourly_activity.csv")

LEVELS = ["INFO", "WARNING", "ERROR", "CRITICAL", "DEBUG"]


def create_sample_logs(folder):
    os.makedirs(folder, exist_ok=True)
    random.seed(10912)

    files = {
        "webserver.log": ("web", [
            ("INFO", "Request served successfully"),
            ("INFO", "User login successful"),
            ("WARNING", "Slow response detected"),
            ("ERROR", "404 page not found"),
            ("ERROR", "500 internal server error"),
            ("DEBUG", "Cache lookup completed"),
        ]),
        "database.log": ("db", [
            ("INFO", "Query executed"),
            ("INFO", "Connection opened"),
            ("WARNING", "Connection pool almost full"),
            ("ERROR", "Query timeout"),
            ("ERROR", "Deadlock detected"),
            ("CRITICAL", "Database connection lost"),
        ]),
        "auth.log": ("auth", [
            ("INFO", "Password changed"),
            ("INFO", "Token refreshed"),
            ("WARNING", "Multiple failed login attempts"),
            ("ERROR", "Invalid token"),
            ("CRITICAL", "Unauthorized access attempt"),
            ("DEBUG", "Session created"),
        ]),
    }

    for filename, (module, messages) in files.items():
        lines = []

        for _ in range(random.randint(60, 90)):
            level, message = random.choice(messages)
            hour = random.randint(0, 23)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            day = random.randint(1, 3)

            stamp = f"2026-12-{day:02d} {hour:02d}:{minute:02d}:{second:02d}"
            lines.append(f"{stamp} {level} [{module}] {message}")

        lines.sort()
        lines.insert(5, "this line is corrupted and cannot be parsed")
        lines.insert(20, "")

        with open(os.path.join(folder, filename), "w",
                  encoding="utf-8") as file:
            file.write("\n".join(lines) + "\n")

    print(f"Sample log files created in: {folder}")


def parse_line(line):
    parts = line.strip().split(" ", 4)

    if len(parts) < 5:
        return None

    date_text, time_text, level, module, message = parts

    if level not in LEVELS or not module.startswith("["):
        return None

    try:
        timestamp = datetime.strptime(
            f"{date_text} {time_text}", "%Y-%m-%d %H:%M:%S"
        )
    except ValueError:
        return None

    return {
        "time": timestamp,
        "level": level,
        "module": module.strip("[]"),
        "message": message
    }


def read_log_file(path):
    entries = []
    bad_lines = 0

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            entry = parse_line(line)

            if entry is None:
                bad_lines += 1
            else:
                entry["file"] = os.path.basename(path)
                entries.append(entry)

    return entries, bad_lines


def load_all_logs(folder):
    all_entries = []
    per_file = {}

    if not os.path.isdir(folder):
        raise FileNotFoundError(f"Folder not found: {folder}")

    log_files = sorted(
        f for f in os.listdir(folder) if f.endswith(".log")
    )

    if not log_files:
        raise FileNotFoundError("No .log files found in the folder")

    for name in log_files:
        try:
            entries, bad = read_log_file(
                os.path.join(folder, name)
            )
        except (OSError, UnicodeDecodeError) as error:
            print(f"Skipping {name}: {error}")
            continue

        per_file[name] = {
            "entries": len(entries),
            "bad": bad
        }

        all_entries.extend(entries)

    return all_entries, per_file


def count_by(entries, key):
    counts = {}

    for entry in entries:
        counts[entry[key]] = counts.get(entry[key], 0) + 1

    return counts


def analyse(entries):
    if not entries:
        raise ValueError("No valid log entries found.")

    result = {}
    result["total"] = len(entries)
    result["by_level"] = count_by(entries, "level")
    result["by_module"] = count_by(entries, "module")
    result["by_file"] = count_by(entries, "file")

    problems = [
        e for e in entries
        if e["level"] in ("ERROR", "CRITICAL")
    ]

    result["problem_count"] = len(problems)

    messages = {}

    for entry in problems:
        key = (
            entry["level"],
            entry["module"],
            entry["message"]
        )
        messages[key] = messages.get(key, 0) + 1

    result["problem_messages"] = sorted(
        messages.items(),
        key=lambda item: item[1],
        reverse=True
    )

    hours = {h: 0 for h in range(24)}

    for entry in entries:
        hours[entry["time"].hour] += 1

    result["by_hour"] = hours
    result["busiest_hour"] = max(hours, key=hours.get)

    days = {}

    for entry in entries:
        day = entry["time"].strftime("%Y-%m-%d")
        days[day] = days.get(day, 0) + 1

    result["by_day"] = days

    times = [e["time"] for e in entries]
    result["first"] = min(times)
    result["last"] = max(times)

    return result


def write_report(stats, per_file, folder):
    total = stats["total"]
    lines = []

    lines.append("=" * 60)
    lines.append("            LOG ANALYSIS REPORT")
    lines.append("=" * 60)
    lines.append(
        f"Generated on : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )
    lines.append("Prepared by : Nitish Kumar (Roll No. 10912)")
    lines.append(f"Folder       : {os.path.basename(folder)}")
    lines.append(
        f"Log period   : {stats['first']} to {stats['last']}"
    )

    lines.append("")
    lines.append("1. FILES PROCESSED")
    lines.append("-" * 60)
    lines.append(f"{'File':<20}{'Valid lines':>14}{'Bad lines':>14}")

    for name, info in per_file.items():
        lines.append(
            f"{name:<20}{info['entries']:>14}{info['bad']:>14}"
        )

    lines.append(f"Total valid entries: {total}")

    lines.append("")
    lines.append("2. ENTRIES BY LEVEL")
    lines.append("-" * 60)

    for level in LEVELS:
        count = stats["by_level"].get(level, 0)
        percent = count / total * 100 if total else 0
        bar = "#" * int(percent // 2)
        lines.append(
            f"{level:<10}{count:>6} {percent:>5.1f}% {bar}"
        )

    lines.append("")
    lines.append("3. ENTRIES BY MODULE")
    lines.append("-" * 60)

    for module, count in sorted(stats["by_module"].items()):
        lines.append(f"{module:<10}{count:>6}")

    lines.append("")
    lines.append("4. TOP ERRORS / CRITICAL MESSAGES")
    lines.append("-" * 60)

    for (level, module, message), count in stats["problem_messages"][:8]:
        lines.append(
            f"{count:>4} x [{level}] [{module}] {message}"
        )

    lines.append("")
    lines.append("5. ACTIVITY")
    lines.append("-" * 60)
    lines.append(
        f"Busiest hour : {stats['busiest_hour']:02d}:00 "
        f"({stats['by_hour'][stats['busiest_hour']]} entries)"
    )

    for day, count in sorted(stats["by_day"].items()):
        lines.append(f"{day} : {count} entries")

    lines.append("")
    problem_rate = stats["problem_count"] / total * 100 if total else 0

    lines.append("6. HEALTH SUMMARY")
    lines.append("-" * 60)
    lines.append(
        f"Errors + Critical: {stats['problem_count']} "
        f"({problem_rate:.1f}% of all entries)"
    )

    if problem_rate > 25:
        lines.append("Status: ATTENTION NEEDED - high error rate")
    elif problem_rate > 10:
        lines.append("Status: WARNING - moderate error rate")
    else:
        lines.append("Status: HEALTHY")

    lines.append("=" * 60)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")

    with open(ERROR_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["level", "module", "message", "count"])

        for (level, module, message), count in stats["problem_messages"]:
            writer.writerow([level, module, message, count])

    with open(HOURLY_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["hour", "entries"])

        for hour, count in stats["by_hour"].items():
            writer.writerow([f"{hour:02d}:00", count])

    return "\n".join(lines)


def search_logs(entries):
    keyword = input("Enter keyword to search: ").strip().lower()

    if not keyword:
        print("Keyword cannot be empty.")
        return

    matches = [
        e for e in entries
        if keyword in e["message"].lower()
    ]

    print(f"{len(matches)} matching entries found.")

    for entry in matches[:10]:
        print(
            f" {entry['time']} {entry['level']:<9}"
            f"[{entry['module']}] {entry['message']}"
        )

    if len(matches) > 10:
        print(" ... (showing first 10)")


def main():
    print("=" * 50)
    print(" MULTI-FILE LOG ANALYZER & REPORT GENERATOR")
    print(" Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    folder = LOG_FOLDER

    if not os.path.isdir(folder):
        create_sample_logs(folder)

    try:
        entries, per_file = load_all_logs(folder)
    except FileNotFoundError as error:
        print("Error:", error)
        return

    if not entries:
        print("No valid log entries found.")
        return

    stats = analyse(entries)
    report_text = write_report(stats, per_file, folder)

    print(report_text)

    print(
        f"\nFiles written:\n {REPORT_FILE}\n "
        f"{ERROR_CSV}\n {HOURLY_CSV}"
    )

    while True:
        answer = input(
            "\nSearch logs by keyword? (y/n): "
        ).strip().lower()

        if answer == "y":
            search_logs(entries)
        elif answer == "n":
            print("Done. Goodbye!")
            break
        else:
            print("Please type y or n.")


if __name__ == "__main__":
    main()