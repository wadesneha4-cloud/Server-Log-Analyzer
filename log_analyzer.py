import os


def parse_log_line(line):
    parts = line.strip().split(" ", 3)
    if len(parts) == 4:
        return {
            "date": parts[0],
            "time": parts[1],
            "status": parts[2],
            "message": parts[3],
        }
    return None


def generate_report(error_logs):
    total_errors = len(error_logs)
    if total_errors == 0:
        return "SERVER LOG SUMMARY REPORT\n-------------------------\nNo ERROR or CRITICAL logs found.\n"

    timestamps = [f"{log['date']} {log['time']}" for log in error_logs]
    first_error_time = min(timestamps)
    last_error_time = max(timestamps)

    report_lines = [
        "=========================================",
        "       SERVER LOG SUMMARY REPORT         ",
        "=========================================",
        f"Total Critical/Error Events : {total_errors}",
        f"First Error Recorded At     : {first_error_time}",
        f"Latest Error Recorded At    : {last_error_time}",
        "-----------------------------------------",
        "DETAILED ERROR LOGS:",
        "-----------------------------------------",
    ]

    for log in error_logs:
        report_lines.append(
            f"[{log['date']} {log['time']}] [{log['status']}] - {log['message']}"
        )

    report_lines.append("=========================================")
    return "\n".join(report_lines)


def analyze_logs(input_file, output_file):
    try:
        if not os.path.exists(input_file):
            raise FileNotFoundError(
                f"Error: '{input_file}' file not found."
            )

        with open(input_file, "r", encoding="utf-8") as file:
            raw_lines = file.readlines()

        parsed_logs = [parse_log_line(line) for line in raw_lines]
        parsed_logs = [log for log in parsed_logs if log is not None]

        critical_errors = list(
            filter(
                lambda log: log["status"] in ("ERROR", "CRITICAL"), parsed_logs
            )
        )

        report_content = generate_report(critical_errors)
        with open(output_file, "w", encoding="utf-8") as out_file:
            out_file.write(report_content)

        print(f"Success! Report saved to '{output_file}'.")

    except FileNotFoundError as fnf_err:
        print(f"[FileNotFoundError] {fnf_err}")
    except PermissionError:
        print(
            f"[PermissionError] Permission denied for '{input_file}' or '{output_file}'."
        )
    except Exception as e:
        print(f"[Unexpected Error] Something went wrong: {e}")


if __name__ == "__main__":
    print("--- Scenario 1: File Exists ---")
    analyze_logs("server_logs.txt", "error_report.txt")

    print("\n--- Scenario 2: File Missing (Exception Test) ---")
    analyze_logs("missing_logs.txt", "error_report.txt")