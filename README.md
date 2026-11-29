# Campus Device Monitor

## Project Description
The Campus Device Monitor is a Python program designed to manage computer and printer devices on a campus.

It allows users to add, view, search for and update devices. Device information is saved in a CSV text file so that it can be loaded again when the program starts.

## Features
- Add computers and printers.
- View all registered devices.
- Search for a device using its ID.
- Update device status.
- Save device information to a file.
- Load previously saved devices.
- Handle invalid user input.

## Object-Oriented Programming
The project uses a parent class called `Device` and two child classes called `Computer` and `Printer`.

It demonstrates:
- Inheritance
- Encapsulation
- Polymorphism

## Project Files
- `main.py` – Runs the menu and handles user input.
- `device.py` – Contains the device classes.
- `manager.py` – Contains functions for managing and saving devices.
- `devices.txt` – Stores device information.
- `README.md` – Project documentation.

## How to Run
1. Install Python 3.
2. Open the project folder in Terminal.
3. Run the following command:

```bash
python3 main.py
```

## Author
Student project for UFP0007 – Fundamentals of Computing and Software Development.