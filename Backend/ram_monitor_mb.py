import psutil

def bytes_to_mb(value):
    gb = value / (1024 ** 3)
    mb = gb * 1024
    return round(mb, 2)

def get_ram_usage():

    memory = psutil.virtual_memory()

    total = memory.total

    available = memory.available

    used = total - available

    percentage = memory.percent

    return total, available, used, percentage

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
        "total_ram": bytes_to_mb(total),
        "used_ram": bytes_to_mb(used),
        "available_ram": bytes_to_mb(available),
        "ram_percentage": percentage,
        "ram_status": status
    }

    return report

def display_ram_report(report):

    print("\nNETPULSE RAM REPORT")
    print("-------------------")

    print(f"Total RAM: {report['total_ram']} MB / {report['total_ram']} MB")

    print(f"Used RAM: {report['used_ram']} MB / {report['total_ram']} MB")

    print(f"Available RAM: {report['available_ram']} MB / {report['total_ram']} MB")

    print(f"RAM Usage: {report['ram_percentage']}% / 100%")

    print(f"RAM Status: {report['ram_status']}")

if __name__ == "__main__":

    report = get_ram_report()

    display_ram_report(report)