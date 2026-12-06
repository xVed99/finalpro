classDiagram
    Device <|-- Computer
    Device <|-- Printer
    DeviceManager o-- Device

    class Device {
        -device_id
        -name
        -status
        +display_info()
    }

    class Computer {
        -processor
        +display_info()
    }

    class Printer {
        -toner
        +display_info()
        +get_toner()
        +set_toner()
    }

    class DeviceManager {
        -devices
        +add_device()
        +view_devices()
        +search_device()
        +update_status()
        +save_devices()
        +load_devices()
    }
