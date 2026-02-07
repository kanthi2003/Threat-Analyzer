import os


def read_logs(file_path):
    if not os.path.exists(file_path):
        print("❌ Log file not found!")
        return []

    with open(file_path, "r") as file:
        return file.readlines()


def analyze_logs(logs):
    threats = []

    for line in logs:
        if "WARNING" in line or "ERROR" in line:
            threats.append(line.strip())

    return threats


def main():
    print("Starting Threat Analyzer...\n")

    logs = read_logs("logs.txt")

    if not logs:
        print("No logs to analyze.")
        return

    threats = analyze_logs(logs)

    if threats:
        print("⚠️ Potential Threats Found:\n")
        for threat in threats:
            print(threat)
    else:
        print("✅ No threats detected.")


if __name__ == "__main__":
    main()
