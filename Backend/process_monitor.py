
import psutil
import time


def bytes_to_mb(value):

    mb = value / (1024 ** 2)

    return round(mb, 2)


def get_process_report():

    processes = []

    for process in psutil.process_iter():

        try:
            process.cpu_percent(interval=None)

            processes.append(process)

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    time.sleep(1)

    report = []

    for process in processes:

        try:
            name = process.name()

            pid = process.pid

            cpu_usage = process.cpu_percent(interval=None)

            memory = process.memory_info()

            memory_usage = bytes_to_mb(memory.rss)

            status = process.status()

            process_info = {
                "name": name,
                "pid": pid,
                "cpu_usage": cpu_usage,
                "memory_usage": memory_usage,
                "status": status
            }

            report.append(process_info)

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    return report

def get_top_memory_processes(report, limit=5):

    sorted_processes = sorted(
        report,
        key=lambda process: process["memory_usage"],
        reverse=True
    )

    return sorted_processes[:limit]


def get_top_cpu_processes(report, limit=5):

    sorted_processes = sorted(
        report,
        key=lambda process: process["cpu_usage"],
        reverse=True
    )

    return sorted_processes[:limit]

def display_process_report(report):

    print("\nNETPULSE PROCESS REPORT")
    print("-----------------------")

    print("Total Processes:", len(report))

    for process in report:

        print("\nProcess Name:", process["name"])
        print("PID:", process["pid"])
        print("CPU Usage:", process["cpu_usage"], "%")
        print("Memory Usage:", process["memory_usage"], "MB")
        print("Status:", process["status"])
        print("-----------------------")

def display_top_processes(report):

    top_memory = get_top_memory_processes(report)

    top_cpu = get_top_cpu_processes(report)

    print("\n===== TOP 5 RAM CONSUMING PROCESSES =====")

    for process in top_memory:

        print(
            process["name"],
            "| PID:", process["pid"],
            "| RAM:", process["memory_usage"], "MB"
        )

    print("\n===== TOP 5 CPU CONSUMING PROCESSES =====")

    for process in top_cpu:

        print(
            process["name"],
            "| PID:", process["pid"],
            "| CPU:", process["cpu_usage"], "%"
        )

if __name__ == "__main__":

    report = get_process_report()

    display_process_report(report)

    display_top_processes(report)

