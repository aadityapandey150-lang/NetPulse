
import psutil


def get_disk_usage():
    disk_data = []

    partitions = psutil.disk_partitions()

    for partition in partitions:
        try:
            usage = psutil.disk_usage(partition.mountpoint)

            disk_data.append({
                "device": partition.device,
                "mountpoint": partition.mountpoint,
                "filesystem": partition.fstype,
                "total": usage.total,
                "used": usage.used,
                "free": usage.free,
                "percent": usage.percent
            })

        except PermissionError:
            continue

    return disk_data


def get_disk_activity():
    io = psutil.disk_io_counters()

    return {
        "read_bytes": io.read_bytes,
        "write_bytes": io.write_bytes,
        "read_count": io.read_count,
        "write_count": io.write_count
    }


if __name__ == "__main__":

    print("===== NETPULSE DISK MONITOR =====")

    disks = get_disk_usage()

    for disk in disks:
        print("\nDrive:", disk["device"])
        print("Mountpoint:", disk["mountpoint"])
        print("Total:", round(disk["total"] / (1024 ** 3), 2), "GB")
        print("Used:", round(disk["used"] / (1024 ** 3), 2), "GB")
        print("Free:", round(disk["free"] / (1024 ** 3), 2), "GB")
        print("Usage:", disk["percent"], "%")

    activity = get_disk_activity()

    print("\n===== DISK ACTIVITY =====")

    print("Total Read:",
          round(activity["read_bytes"] / (1024 ** 2), 2), "MB")

    print("Total Written:",
          round(activity["write_bytes"] / (1024 ** 2), 2), "MB")
