
# Parent class
class Device:

    def __init__(self, device_id, name, status):
        self.__device_id = device_id
        self.__name = name
        self.__status = status

    # Get device information
    def get_device_id(self):
        return self.__device_id

    def get_name(self):
        return self.__name

    def get_status(self):
        return self.__status

    # Update device name
    def set_name(self, name):
        if name.strip() != "":
            self.__name = name
            return True
        return False

    # Update device status
    def set_status(self, status):
        valid_statuses = ["Working", "Needs Attention", "Out of Service"]

        if status in valid_statuses:
            self.__status = status
            return True

        return False

    # Parent method
    def display_details(self):
        return (
            f"Device ID: {self.__device_id}\n"
            f"Name: {self.__name}\n"
            f"Status: {self.__status}"
        )


# Child class
class Computer(Device):

    def __init__(self, device_id, name, status, processor):
        super().__init__(device_id, name, status)
        self.__processor = processor

    def display_details(self):
        return (
            "COMPUTER INFORMATION\n"
            + super().display_details()
            + f"\nProcessor: {self.__processor}"
        )


# Child class
class Printer(Device):

    def __init__(self, device_id, name, status, toner):
        super().__init__(device_id, name, status)
        self.__toner = toner

    def set_toner(self, toner):
        if 0 <= toner <= 100:
            self.__toner = toner
            return True
        return False

    def display_details(self):
        warning = ""

        if self.__toner <= 20:
            warning = "\nWarning: Low toner!"

        return (
            "PRINTER INFORMATION\n"
            + super().display_details()
            + f"\nToner: {self.__toner}%"
            + warning
        )

    def get_toner(self):
        return self.__toner
