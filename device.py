
class Device:

    def __init__(self, device_id, name):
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
        else:
            return False

    def display_info(self):
        print("Device ID:", self.__device_id)
        print("Name:", self.__name)
        print("Status:", self.__status)

class Computer(Device):

    def __init__(self, device_id, name, processor):
        super().__init__(device_id, name)
        self.processor = processor

    def display_info(self):
        super().display_info()
        print("Processor:", self.processor)

class Printer(Device):

    def __init__(self, device_id, name, toner):
        super().__init__(device_id, name)
        self.toner = toner

    def display_info(self):
        super().display_info()
        print("Toner:", self.toner)

        if self.toner < 20:
            print("Warning: Low toner!")
