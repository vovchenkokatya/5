import sys
from pathlib import Path

def parse_log_line(line: str) -> dict:
    parts = line.strip().split(maxsplit=3)
    return {"date": parts[0], "time": parts[1], "level": parts[2], "message": parts[3]}

def load_logs(file_path: str) -> list:
    path = Path(file_path)
    file_lines = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file.readlines():
                one_line = parse_log_line(line)
                file_lines.append(one_line)

    except FileNotFoundError:
        print("File by this path doesn\'t exist.")

    return file_lines

def filter_logs_by_level(logs: list, level: str) -> list:
    return [log for log in logs if log["level"] == level.upper()]

def count_logs_by_level(logs: list) -> dict:
    lvl_counter = {}
    for log in logs:
        lvl_key = log.get("level")
        if lvl_key not in lvl_counter:
            lvl_counter[lvl_key] = 1
        else:
            lvl_counter[lvl_key] += 1
    return lvl_counter

def display_log_counts(counts: dict):
    print(f"{'Рівень логування':<17}| Кількість")
    print("-" * 17 + "|" + "-" * 10)
    for k, v in counts.items():
        print(f"{k:<17}| {v}")

def main():
    if len(sys.argv) < 2:
        print("Використання: python3 main.py <шлях_до_файлу> [рівень]")
        sys.exit(1)

    file_name = sys.argv[1]

    if len(sys.argv) > 2:
        level = sys.argv[2]
    else:
        level = None

    logs = load_logs(file_name)

    if not logs:
        print("Файл порожній або не знайдено.")
        return

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level:
        filtered = filter_logs_by_level(logs, level)
        print(f"Details for log with filter '{level.upper()}':")
        for log in filtered:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()