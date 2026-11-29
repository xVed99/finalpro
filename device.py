
class Device:

    def __init__(self, device_id, name):
        if device_id <= 0:
            raise ValueError("Invalid device ID")

        if name.strip() == "":
            raise ValueError("Device name cannot be empty")

        self.__device_id = device_id
        self.__name = name
        self.__status = "Working"

    def get_device_id(self):
        return self.__device_id

    def get_name(self):
        return self.__name

    def get_status(self):
        return self.__status

    def set_status(self, status):
        if status == "Working" or status == "Needs Attention":
            self.__status = status
            return True
        return False

    def display_info(self):
        print("Device ID:", self.__device_id)
        print("Name:", self.__name)
        print("Status:", self.__status)


class Computer(Device):

    def __init__(self, device_id, name, processor):
        super().__init__(device_id, name)

        if processor.strip() == "":
            raise ValueError("Processor cannot be empty")

        self.__processor = processor

    def get_processor(self):
        return self.__processor

    def set_processor(self, processor):
        if processor.strip() != "":
            self.__processor = processor
            return True
        return False

    def display_info(self):
        super().display_info()
        print("Processor:", self.__processor)


class Printer(Device):

    def __init__(self, device_id, name, toner):
        super().__init__(device_id, name)

        if toner < 0 or toner > 100:
            raise ValueError("Invalid toner level")

        self.__toner = toner

    def get_toner(self):
        return self.__toner

    def set_toner(self, toner):
        if 0 <= toner <= 100:
            self.__toner = toner
            return True
        return False

    def display_info(self):
        super().display_info()
        print("Toner:", self.__toner)

        if self.__toner < 20:
            print("Warning: Low toner!")
