import subprocess
import csv
import time

def get_gpu_info():

    command = [
        "nvidia-smi",
        "--query-gpu=name,utilization.gpu,memory.total,memory.used,memory.free",
        "--format=csv,noheader,nounits"
    ]

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        rows = csv.reader(result.stdout.strip().splitlines())

        gpu_list = []

        for row in rows:

            if len(row) < 5:
                continue

            gpu_info = {
                "name": row[0].strip(),
                "gpu_usage": parse_gpu_value(row[1]),
                "memory_total": parse_gpu_value(row[2]),
                "memory_used": parse_gpu_value(row[3]),
                "memory_free": parse_gpu_value(row[4])
            }

            gpu_list.append(gpu_info)

        if not gpu_list:
            return {"error": "No GPU information available"}

        return gpu_list

    except FileNotFoundError:
        return {"error": "nvidia-smi not found"}

    except subprocess.CalledProcessError as e:
        return {"error": e.stderr.strip() or str(e)}

    except subprocess.TimeoutExpired:
        return {"error": "GPU monitoring timed out"}


def parse_gpu_value(value):

    try:
        return float(value.strip())

    except (ValueError, AttributeError):
        return None

def display_gpu_info():

    gpu_list = get_gpu_info()

    print("\n===== NETPULSE GPU REPORT =====")

    if isinstance(gpu_list, dict) and "error" in gpu_list:

        print("Error:", gpu_list["error"])
        return

    for gpu in gpu_list:

        print("\nGPU Name:", gpu["name"])

        print(
            "GPU Utilization:",
            gpu["gpu_usage"] if gpu["gpu_usage"] is not None else "N/A",
            "%"
        )

        print(
            "Total VRAM:",
            gpu["memory_total"] if gpu["memory_total"] is not None else "N/A",
            "MB"
        )

        print(
            "Used VRAM:",
            gpu["memory_used"] if gpu["memory_used"] is not None else "N/A",
            "MB"
        )

        print(
            "Free VRAM:",
            gpu["memory_free"] if gpu["memory_free"] is not None else "N/A",
            "MB"
        )

    print("\n================================")

def monitor_gpu_over_time(duration=10, interval=2):

    if duration <= 0 or interval <= 0:
        raise ValueError("Duration and interval must be positive")

    print("\n===== LIVE GPU MONITORING =====")

    start_time = time.time()

    while time.time() - start_time < duration:

        gpu_list = get_gpu_info()

        if isinstance(gpu_list, dict) and "error" in gpu_list:

            print("Error:", gpu_list["error"])
            break

        for gpu in gpu_list:

            print("\nGPU:", gpu["name"])

            print(
                "Utilization:",
                gpu["gpu_usage"] if gpu["gpu_usage"] is not None else "N/A",
                "%"
            )

            print(
                "VRAM Used:",
                gpu["memory_used"] if gpu["memory_used"] is not None else "N/A",
                "MB"
            )

        remaining = duration - (time.time() - start_time)

        if remaining > 0:
            time.sleep(min(interval, remaining))

if __name__ == "__main__":

    display_gpu_info()

    monitor_gpu_over_time()