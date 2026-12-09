
import subprocess
import platform
import re


def create_ping_command(domain, count):
    system = platform.system()

    if system == "Windows":
        return ["ping", "-n", str(count), domain]
    else:
        return ["ping", "-c", str(count), domain]


def extract_latencies(output):
    if platform.system() == "Windows":
        pattern = r"time[=<](\d+)ms"
    else:
        pattern = r"time[=<]([\d.]+)\s*ms"

    matches = re.findall(pattern, output)
    return [float(value) for value in matches]


def calculate_packet_loss(sent, received):
    lost = sent - received
    return round((lost / sent) * 100, 2)


def calculate_jitter(latencies):
    if len(latencies) < 2:
        return 0

    differences = []

    for i in range(1, len(latencies)):
        difference = abs(latencies[i] - latencies[i - 1])
        differences.append(difference)

    return round(sum(differences) / len(differences), 2)


def check_ping(domain, count=10):
    command = create_ping_command(domain, count)

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=count * 3 + 10
        )

        latencies = extract_latencies(result.stdout)
        received = len(latencies)

        packet_loss = calculate_packet_loss(count, received)

        if latencies:
            minimum = min(latencies)
            maximum = max(latencies)
            average = sum(latencies) / received
            jitter = calculate_jitter(latencies)
        else:
            minimum = maximum = average = jitter = None

        return {
            "sent": count,
            "received": received,
            "packet_loss": packet_loss,
            "minimum": minimum,
            "maximum": maximum,
            "average": round(average, 2) if average is not None else None,
            "jitter": jitter
        }

    except subprocess.TimeoutExpired:
        return None

def classify_latency(result):
    if result < 50:
        return "Excellent"

    elif result < 100:
        return "Good"

    elif result < 200:
        return "High"

    else:
        return "Very High"


def display_report(domain, result):
    print("\nNETPULSE NETWORK REPORT")
    print("-----------------------")

    print("Destination:", domain)
    print("Packets sent:", result["sent"])
    print("Packets received:", result["received"])
    print("Packet loss:", result["packet_loss"], "%")

    if result["average"] is not None:

        print("Minimum latency:", result["minimum"], "ms -",
              classify_latency(result["minimum"]))

        print("Maximum latency:", result["maximum"], "ms -",
              classify_latency(result["maximum"]))

        print("Average latency:", result["average"], "ms -",
              classify_latency(result["average"]))

        print("Jitter:", result["jitter"], "ms")

    else:
        print("No successful ping responses.")


def main():
    domain = input("Enter domain name: ").strip().lower()

    if not domain:
        print("Domain cannot be empty.")
        return

    result = check_ping(domain, 10)

    if result is None:
        print("Ping operation timed out.")
        return

    display_report(domain, result)


if __name__ == "__main__":
    main()

