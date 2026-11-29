from device import Computer, Printer
from manager import add_device, view_devices, search_device
from manager import update_device, save_devices, load_devices


devices = load_devices("devices.txt")


while True:

    print("\n===== CAMPUS DEVICE MONITOR =====")
    print("1. Add a device")
    print("2. View all devices")
    print("3. Search for a device")
    print("4. Update device status")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:
            device_id = int(input("Enter device ID: "))

            if device_id <= 0:
                print("ID must be a positive number.")
                continue

            name = input("Enter device name: ").strip()

            if name == "":
                print("Name cannot be empty.")
                continue

            print("1. Computer")
            print("2. Printer")

            device_type = input("Choose device type: ")

            if device_type == "1":
                processor = input("Enter processor: ").strip()

                if processor == "":
                    print("Processor cannot be empty.")
                    continue

                device = Computer(device_id, name, processor)

            elif device_type == "2":
                toner = int(input("Enter toner level (0-100): "))

                if toner < 0 or toner > 100:
                    print("Toner must be between 0 and 100.")
                    continue

                device = Printer(device_id, name, toner)

            else:
                print("Invalid device type.")
                continue

            if add_device(devices, device):
                print("Device added successfully.")
            else:
                print("Device ID already exists.")

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "2":
        view_devices(devices)

    elif choice == "3":

        try:
            device_id = int(input("Enter device ID to search: "))
            device = search_device(devices, device_id)

            if device is None:
                print("Device not found.")
            else:
                device.display_info()

        except ValueError:
            print("Please enter a valid ID.")

    elif choice == "4":

        try:
            device_id = int(input("Enter device ID: "))

            print("1. Working")
            print("2. Needs Attention")

            status_choice = input("Choose new status: ")

            if status_choice == "1":
                status = "Working"
            elif status_choice == "2":
                status = "Needs Attention"
            else:
                print("Invalid status.")
                continue

            if update_device(devices, device_id, status):
                print("Device updated successfully.")
            else:
                print("Device not found.")

        except ValueError:
            print("Please enter a valid ID.")

    elif choice == "5":

        if save_devices(devices, "devices.txt"):
            print("Devices saved successfully.")

        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
