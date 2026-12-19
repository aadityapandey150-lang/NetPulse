from network_interface_monitor import get_network_interfaces
from network_speed_monitor import get_network_speed_once 
from network_logger import log_network_event

def get_network_monitoring_data():
    try:
        log_network_event("Network monitoring started")

        interfaces = get_network_interfaces()
        speed = get_network_speed_once()

        log_network_event("Network monitoring completed successfully")

        return {
            "interfaces": interfaces,
            "network_speed": speed
        }

    except Exception as e:
        log_network_event(
            f"Network monitoring failed: {e}",
            level="error"
        )

        return {
            "error": str(e)
        }
    
if __name__ == "__main__":

    network_data = get_network_monitoring_data()

    print("\n===== NETPULSE NETWORK MONITOR =====")

    if "error" in network_data:
        print("Error:", network_data["error"])

    else:
        print("\nNetwork Interfaces:")
        print(network_data["interfaces"])

        print("\nNetwork Speed:")
        print("Download:", network_data["network_speed"]["download"], "MB/s")
        print("Upload:", network_data["network_speed"]["upload"], "MB/s")