
import csv
from device import Device, Computer, Printer


# Load devices from the file
def load_devices(filename):
    devices = []

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                try:
                    if len(row) != 5:
                        continue

                    device_type = row[0]
                    device_id = int(row[1])
                    name = row[2]
                    status = row[3]

                    if device_type == "Computer":
                        device = Computer(
                            device_id, name, status, row[4]
                        )

                    elif device_type == "Printer":
                        toner = int(row[4])

                        if not 0 <= toner <= 100:
                            continue

                        device = Printer(
                            device_id, name, status, toner
                        )

                    else:
                        continue

                    if status not in [
                        "Working",
                        "Needs Attention",
                        "Out of Service"
                    ]:
                        continue

                    devices.append(device)

                except (ValueError, TypeError):
                    continue

    except FileNotFoundError:
        print("Data file not found. A new file will be created.")

    return devices


# Save devices to the file
def save_devices(devices, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        for device in devices:

            if isinstance(device, Computer):
                writer.writerow([
                    "Computer",
                    device.get_device_id(),
                    device.get_name(),
                    device.get_status(),
                    device._Computer__processor
                ])

            elif isinstance(device, Printer):
                writer.writerow([
                    "Printer",
                    device.get_device_id(),
                    device.get_name(),
                    device.get_status(),
                    device.get_toner()
                ])


# Add a device
def add_device(devices, device):
    if find_device(devices, device.get_device_id()) is not None:
        return False

    devices.append(device)
    return True


# Find a device
def find_device(devices, device_id):
    for device in devices:
        if device.get_device_id() == device_id:
            return device

    return None


# Update device status
def update_device(devices, device_id, new_status):
    device = find_device(devices, device_id)

    if device is not None:
        return device.set_status(new_status)

    return False


# Display all devices
def view_devices(devices):
    if len(devices) == 0:
        print("No devices found.")
        return

    for device in devices:
        print("------------------------------")
        print(device.display_details())
