import csv
from device import Computer, Printer


def add_device(devices, device):
    for item in devices:
        if item.get_device_id() == device.get_device_id():
            return False

    devices.append(device)
    return True


def view_devices(devices):
    if len(devices) == 0:
        print("No devices found.")
        return

    for device in devices:
        print("--------------------")
        device.display_info()


def search_device(devices, device_id):
    for device in devices:
        if device.get_device_id() == device_id:
            return device

    return None


def update_device(devices, device_id, new_status):
    device = search_device(devices, device_id)

    if device is None:
        return False

    return device.set_status(new_status)


def save_devices(devices, filename):
    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)

            for device in devices:
                if isinstance(device, Computer):
                    writer.writerow([
                        "Computer",
                        device.get_device_id(),
                        device.get_name(),
                        device.get_status(),
                        device.get_processor()
                    ])

                elif isinstance(device, Printer):
                    writer.writerow([
                        "Printer",
                        device.get_device_id(),
                        device.get_name(),
                        device.get_status(),
                        device.get_toner()
                    ])

        return True

    except OSError:
        print("Error saving devices.")
        return False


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

                    if device_id <= 0 or name.strip() == "":
                        continue

                    if device_type == "Computer":
                        device = Computer(device_id, name, row[4])

                    elif device_type == "Printer":
                        device = Printer(device_id, name, int(row[4]))

                    else:
                        continue

                    if not device.set_status(status):
                        continue

                    add_device(devices, device)

                except ValueError:
                    continue

    except FileNotFoundError:
        print("No saved devices found. Starting with an empty list.")

    except OSError:
        print("Error loading saved devices.")

    return devices
