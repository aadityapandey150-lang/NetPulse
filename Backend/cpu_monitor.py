
import psutil
import urllib.request
import json
import re


def get_cpu_usage():

    usage = psutil.cpu_percent(interval=1)

    return usage


def classify_cpu_usage(usage):

    if usage < 40:
        return "Low"

    elif usage < 70:
        return "Moderate"

    elif usage < 90:
        return "High"

    else:
        return "Very High"



def get_cpu_temp():

    url = "http://localhost:8085/data.json"

    try:
        response = urllib.request.urlopen(url, timeout=3)
        data = json.loads(response.read().decode("utf-8"))

        temperatures = {}

        def find_temps(node, parent_path=""):

            name = node.get("Text", "")
            current_path = parent_path + " " + name

            is_cpu = "intel core i5-13420h" in current_path.lower()

            if is_cpu and node.get("Type") == "Temperature":

                value = node.get("Value", "")

                match = re.search(r"-?\d+(\.\d+)?", str(value))

                if match:

                    temp = float(match.group())

                    if "cpu package" in name.lower():
                        temperatures["CPU Package"] = temp

                    elif "core average" in name.lower():
                        temperatures["Core Average"] = temp

                    elif "core max" in name.lower():
                        temperatures["Core Maximum"] = temp

            for child in node.get("Children", []):
                find_temps(child, current_path)

        find_temps(data)

        return temperatures if temperatures else None

    except Exception as error:
        print("Temperature monitoring error:", error)
        return None

def get_cpu_report():

    usage = get_cpu_usage()

    status = classify_cpu_usage(usage)

    temperatures = get_cpu_temp()

    report = {
        "cpu_usage": usage,
        "cpu_status": status,
        "logical_cores": psutil.cpu_count(logical=True),
        "cpu_temperatures": temperatures
    }

    return report


def display_cpu_report(report):

    print("\nNETPULSE CPU REPORT")
    print("-------------------")

    print("CPU Usage:", report["cpu_usage"], "%")
    print("CPU Status:", report["cpu_status"])
    print("Logical Cores:", report["logical_cores"])

    print("\nCPU TEMPERATURE")
    print("---------------")

    temperatures = report["cpu_temperatures"]

    if temperatures:
        for sensor, value in temperatures.items():
            print(sensor + ":", value, "°C")
    else:
        print("Temperature unavailable")


if __name__ == "__main__":

    report = get_cpu_report()

    display_cpu_report(report)
