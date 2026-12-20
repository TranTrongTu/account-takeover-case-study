# The data files

Both files are copied from the case study, with its column titles. The one change in format: amounts are written without thousands separators (`1000000`, not `1,000,000`). Both files are UTF-8.

## customers.csv

One row per customer.

| Column | Meaning |
|---|---|
| `Customer` | Name. Links to `Customer` in `transactions.csv` |
| `Home` | City where the customer lives |
| `Usual device` | ID of the device the customer normally uses |
| `What we know` | Background: complaints, travel habits, what the bank did. Context, not proof |

## transactions.csv

One row per payment.

| Column | Meaning | Keep in mind |
|---|---|---|
| `#` | Transaction number | A label only |
| `Customer` | Whose account paid | Not proof of who made the payment |
| `Time (GMT+7)` | When it happened, in Vietnam time | The local time abroad is different |
| `Amount (VND)` | Amount in Vietnamese dong | |
| `Vendor` | Shop or service that was paid | Says nothing about where the buyer was |
| `Latitude` | North or south position, -90 to 90 | The position the device reported; it can be faked |
| `Longitude` | East or west position, -180 to 180 | Read together with `Latitude` |
| `IP address` | Network address of the request | A VPN can make it point to another place |
| `Device ID` | ID of the device that paid, as a MAC address or a UUID | Can be copied |
