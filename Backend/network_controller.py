from network_interface_monitor import get_network_interfaces
from network_speed_monitor import get_network_speed_once 
from network_logger import log_network_event

def get_network_monitoring_data():

    log_network_event("Network monitoring started")

    interfaces = None
    speed = None

    try:
        interfaces = get_network_interfaces()
        log_network_event("Network interfaces retrieved successfully")

    except Exception as e:
        log_network_event(
            f"Interface monitoring failed: {e}",
            level="error"
        )

    try:
        speed = get_network_speed_once()
        log_network_event("Network speed retrieved successfully")

    except Exception as e:
        log_network_event(
            f"Network speed monitoring failed: {e}",
            level="error"
        )

    log_network_event("Network monitoring process finished")

    return {
        "interfaces": interfaces,
        "network_speed": speed
    }

def display_network_summary(network_data):

    print("\n========== NETPULSE SUMMARY ==========")

    interfaces = network_data["interfaces"]
    speed = network_data["network_speed"]

    print("\n--- Network Interfaces ---")

    if interfaces is not None:
        for interface in interfaces:
            print(interface)
    else:
        print("Interface data unavailable")

    print("\n--- Network Speed ---")

    if speed is not None:
        print("Download:", speed["download"], "MB/s")
        print("Upload:", speed["upload"], "MB/s")
    else:
        print("Network speed data unavailable")

    print("\n======================================")

if __name__ == "__main__":

    network_data = get_network_monitoring_data()

    print("\n===== NETPULSE NETWORK MONITOR =====")

    print("\nNetwork Interfaces:")
    print(network_data["interfaces"])

    print("\nNetwork Speed:")
    print(network_data["network_speed"])