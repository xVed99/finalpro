
from device import Computer, Printer
from manager import (
    load_devices,
    save_devices,
    add_device,
    find_device,
    update_device,
    view_devices
)

FILENAME = "devices.txt"


# Get a valid positive device ID
def get_device_id():
    try:
        device_id = int(input("Enter device ID: "))

        if device_id > 0:
            return device_id

        print("Device ID must be positive.")

    except ValueError:
        print("Please enter a valid number.")

    return None


# Add a new device
def add_new_device(devices):
    device_id = get_device_id()

    if device_id is None:
        return

    if find_device(devices, device_id) is not None:
        print("Device ID already exists.")
        return

    name = input("Enter device name: ").strip()

    if name == "":
        print("Device name cannot be empty.")
        return

    print("1. Computer")
    print("2. Printer")

    choice = input("Select device type: ")

    status = input(
        "Enter status (Working, Needs Attention, Out of Service): "
    ).strip()

    if status not in ["Working", "Needs Attention", "Out of Service"]:
        print("Invalid status.")
        return

    if choice == "1":
        processor = input("Enter processor: ").strip()

        if processor == "":
            print("Processor cannot be empty.")
            return

        device = Computer(device_id, name, status, processor)

    elif choice == "2":
        try:
            toner = int(input("Enter toner percentage: "))

            if not 0 <= toner <= 100:
                print("Toner must be between 0 and 100.")
                return

        except ValueError:
            print("Invalid toner value.")
            return

        device = Printer(device_id, name, status, toner)

    else:
        print("Invalid device type.")
        return

    if add_device(devices, device):
        save_devices(devices, FILENAME)
        print("Device added successfully.")


# Search for a device
def search_device(devices):
    device_id = get_device_id()

    if device_id is None:
        return

    device = find_device(devices, device_id)

    if device is not None:
        print(device.display_details())
    else:
        print("Device not found.")


# Update device status
def change_device_status(devices):
    device_id = get_device_id()

    if device_id is None:
        return

    print("1. Working")
    print("2. Needs Attention")
    print("3. Out of Service")

    choice = input("Choose new status: ")

    statuses = {
        "1": "Working",
        "2": "Needs Attention",
        "3": "Out of Service"
    }

    if choice not in statuses:
        print("Invalid status choice.")
        return

    if update_device(devices, device_id, statuses[choice]):
        save_devices(devices, FILENAME)
        print("Device status updated.")
    else:
        print("Device not found.")


# Main program
def main():
    devices = load_devices(FILENAME)

    while True:
        print("\n===== CAMPUS DEVICE MONITOR =====")
        print("1. Add a device")
        print("2. View all devices")
        print("3. Search for a device")
        print("4. Update device status")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_new_device(devices)

        elif choice == "2":
            view_devices(devices)

        elif choice == "3":
            search_device(devices)

        elif choice == "4":
            change_device_status(devices)

        elif choice == "5":
            save_devices(devices, FILENAME)
            print("Devices saved successfully.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
