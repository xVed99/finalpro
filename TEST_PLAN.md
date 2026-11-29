# Campus Device Monitor – Test Plan

## Testing Objectives
The purpose of testing is to check that the Campus Device Monitor works correctly, accepts valid information, rejects invalid information and saves device records successfully.

## Test Cases

| Test | Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Add computer with ID 3 | Device added successfully | Device added successfully | Pass |
| 2 | View all devices | All saved devices displayed | Devices displayed | Pass |
| 3 | Search for device ID 3 | Computer Lab 1 displayed | Computer Lab 1 displayed | Pass |
| 4 | Update device ID 3 to Needs Attention | Status updated | Status updated | Pass |
| 5 | Search for ID 99 | Device not found message | Device not found message | Pass |
| 6 | Add printer with ID 4 and toner 10 | Printer added successfully | Printer added successfully | Pass |
| 7 | Exit the program | Devices saved successfully | Devices saved successfully | Pass |
| 8 | Restart the program | Previously saved devices loaded | Devices loaded successfully | Pass |
| 9 | Display printer with toner 10 | Low toner warning displayed | Low toner warning displayed | Pass |
| 10 | Enter duplicate device ID 3 | Duplicate ID rejected | Device ID already exists. | Pass |
| 11 | Enter toner level 150 | Invalid toner level rejected | Toner must be between 0 and 100. | Pass |
| 12 | Enter invalid menu choice 9 | Invalid choice message displayed | Invalid choice. Please try again. | Pass |

## Testing Summary
The initial tests confirmed that devices can be added, viewed, searched and updated. The program also successfully saved device information and loaded it again after restarting.

Additional tests are still required for duplicate IDs, invalid toner levels and invalid menu choices.