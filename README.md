# Automated License Auditor 

## Overview
In large companies, tracking inactive software licenses can be a tedious manual task that often falls behind, resulting in thousands of dollars wasted on unused subscriptions. 

This Python automation script identifies users who have not logged in within a specified timeframe (e.g., 90 days) and automatically generates a report of licenses that are ready to be revoked.

## Business Value
* **Direct Cost Savings:** Automatically identifies unused licenses, allowing the IT department to cancel or reassign them.
* **Operational Agility:** Turns a manual Excel filtering task into a script that runs faster.
* **Data Integrity:** Reads and generates actionable CSV reports.

## Technologies Used
* **Python 3.x:** Programming language.
* **`csv` module:** Used for reading the raw export and generating the final output report.
* **`datetime` module:** Calculates exact inactivity periods based on the current system date.

## How to Run It
1. Clone this repository.
2. Ensure your raw data export is named `active_licenses.csv` and placed in the same folder.
3. Run the script:
   license_auditor.py
