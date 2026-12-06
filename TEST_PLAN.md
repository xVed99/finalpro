# CAMPUS DEVICE MONITOR - TEST PLAN

## 1. Purpose

The purpose of this test plan is to check whether the Campus Device Monitor works correctly and handles normal, boundary and invalid inputs.

## 2. Test Cases

| Test | Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Add computer with valid details | Computer added successfully | Pending | Pending |
| 2 | Add printer with valid details | Printer added successfully | Pending | Pending |
| 3 | View all devices | All devices displayed | Pending | Pending |
| 4 | Search for an existing ID | Correct device displayed | Pending | Pending |
| 5 | Search for ID 99 | Device not found | Pending | Pending |
| 6 | Update status to Working | Status updated | Pending | Pending |
| 7 | Update status to Needs Attention | Status updated | Pending | Pending |
| 8 | Enter menu option 10 | Invalid choice message | Pending | Pending |
| 9 | Enter an invalid device ID | Validation message | Pending | Pending |
| 10 | Enter invalid printer toner value | Invalid value rejected | Pending | Pending |
| 11 | Restart application | Saved devices loaded | Pending | Pending |

## 3. Testing Categories

### Normal Testing

Tests 1, 2, 3, 4, 6 and 7 check normal operations.

### Boundary Testing

Test 10 should also check the minimum and maximum permitted toner values.

### Invalid Input Testing

Tests 5, 8, 9 and 10 check invalid inputs.

### Data Persistence Testing

Test 11 checks whether device data is saved and loaded correctly.

## 4. Conclusion

The actual results and pass/fail status will be completed after the testing process.
