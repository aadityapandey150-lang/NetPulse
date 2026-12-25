import psutil

def bytes_to_gb(value):
    gb = value / (1024 ** 3)
    return round(gb, 2)

def get_ram_usage():

    memory = psutil.virtual_memory()

    total = memory.total

    available = memory.available

    used = total - available

    percentage = memory.percent

    return total, used, available, percentage

def classify_ram_usage(percentage):

    if percentage < 50:
        return "Low"

    elif percentage < 75:
        return "Moderate"

    elif percentage < 90:
        return "High"

    else:
        return "Critical"

def get_ram_report():

    total, used, available, percentage = get_ram_usage()

    status = classify_ram_usage(percentage)

    report = {
        "total_ram": bytes_to_gb(total),
        "used_ram": bytes_to_gb(used),
        "available_ram": bytes_to_gb(available),
        "ram_percentage": percentage,
        "ram_status": status
    }

    return report

def display_ram_report(report):

    print("\nNETPULSE RAM REPORT")
    print("-------------------")

    print(f"Total RAM: {report['total_ram']} GB / {report['total_ram']} GB")

    print(f"Used RAM: {report['used_ram']} GB / {report['total_ram']} GB")

    print(f"Available RAM: {report['available_ram']} GB / {report['total_ram']} GB")

    print(f"RAM Usage: {report['ram_percentage']}% / 100%")

    print(f"RAM Status: {report['ram_status']}")

def get_memory_pressure():

    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()

    available_percentage = (
        memory.available / memory.total
    ) * 100

    if available_percentage <= 10 or swap.percent >= 80:
        pressure = "Critical"

    elif available_percentage <= 20 or swap.percent >= 50:
        pressure = "High"

    else:
        pressure = "Normal"

    return {
        "available_percentage": round(available_percentage, 2),
        "swap_used": bytes_to_gb(swap.used),
        "swap_percentage": swap.percent,
        "memory_pressure": pressure
    }


def display_memory_pressure():

    pressure_data = get_memory_pressure()

    print("\n===== MEMORY PRESSURE ANALYSIS =====")

    print(
        "Available RAM:",
        pressure_data["available_percentage"],
        "%"
    )

    print(
        "Swap Used:",
        pressure_data["swap_used"],
        "GB"
    )

    print(
        "Swap Usage:",
        pressure_data["swap_percentage"],
        "%"
    )

    print(
        "Memory Pressure:",
        pressure_data["memory_pressure"]
    )


if __name__ == "__main__":

    report = get_ram_report()

    display_ram_report(report)