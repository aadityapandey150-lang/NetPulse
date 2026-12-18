
import psutil
import time


def get_network_speed_once():

    old = psutil.net_io_counters()

    time.sleep(1)

    new = psutil.net_io_counters()

    download = (new.bytes_recv - old.bytes_recv) / (1024 ** 2)
    upload = (new.bytes_sent - old.bytes_sent) / (1024 ** 2)

    return {
        "download": round(download, 2),
        "upload": round(upload, 2)
    }

def get_network_speed():

    old_counters = psutil.net_io_counters()

    while True:

        time.sleep(1)

        new_counters = psutil.net_io_counters()

        download = (
            new_counters.bytes_recv - old_counters.bytes_recv
        ) / (1024 ** 2)

        upload = (
            new_counters.bytes_sent - old_counters.bytes_sent
        ) / (1024 ** 2)

        print("\n===== NETPULSE LIVE NETWORK SPEED =====")

        print("Download:", round(download, 2), "MB/s")
        print("Upload:", round(upload, 2), "MB/s")

        old_counters = new_counters


if __name__ == "__main__":
    try:
        get_network_speed()

    except KeyboardInterrupt:
        print("\nNetwork monitoring stopped.")
