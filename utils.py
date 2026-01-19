def read_log_lines(file_path):
    """
    Generator to read large log files line by line.
    Handles encoding issues safely.
    """
    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            yield line


def parse_log_line(line):
    """
    Parses a single log line.
    Raises ValueError if the line is malformed.
    """
    parts = line.strip().split()

    if len(parts) < 10:
        raise ValueError("Malformed log entry")

    status_code = int(parts[8])
    response_size = int(parts[9]) if parts[9].isdigit() else 0

    return status_code, response_size
