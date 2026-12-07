import subprocess
import platform
import time

def create_ping_command(domain):

    system = platform.system()

    if system == "Windows":
        command = ["ping", "-n", "1", domain]

    else:
        command = ["ping", "-c", "1", domain]

    return command

def check_ping(domain):

    command = create_ping_command(domain)

    start_time = time.perf_counter()

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5
        )

        end_time = time.perf_counter()

        if result.returncode == 0:
            latency = (end_time - start_time) * 1000

            return {
                "status": "Reachable",
                "latency": round(latency, 2)
            }

        else:
            return {
                "status": "Unreachable",
                "latency": None
            }

    except subprocess.TimeoutExpired:

        return {
            "status": "Timeout",
            "latency": None
        }

def display_result(domain, result):

    print("\nNETPULSE PING REPORT")
    print("--------------------")

    print("Domain:", domain)
    print("Status:", result["status"])

    if result["latency"] is not None:
        print("Response Time:", result["latency"], "ms")

    else:
        print("Response Time: Not available")

def main():

    domain = input("Enter domain name: ").strip().lower()

    if not domain:
        print("Domain cannot be empty.")
        return

    result = check_ping(domain)

    display_result(domain, result)


if __name__ == "__main__":
    main()