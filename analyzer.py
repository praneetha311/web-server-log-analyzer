from collections import defaultdict
from utils import read_log_lines, parse_log_line


def analyze_logs(file_path):
    """
    Analyzes the log file and returns statistics and error details.
    """
    stats = defaultdict(int)
    errors = []

    for line_no, line in enumerate(read_log_lines(file_path), start=1):
        try:
            status, _ = parse_log_line(line)

            stats["total_requests"] += 1
            stats[f"status_{status}"] += 1

            if status >= 500:
                stats["server_errors"] += 1

        except Exception as e:
            errors.append({
                "line_number": line_no,
                "error": str(e),
                "content": line.strip()
            })

    return dict(stats), errors
