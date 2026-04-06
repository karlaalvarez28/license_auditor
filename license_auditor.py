import csv
from datetime import datetime

input_file = 'active_licenses.csv'
output_file = 'licenses_to_revoke.csv'

# Revoke licenses if a user hasn't logged in for over 90 days
max_inactive_days = 90

today = datetime.now()
revoked_count = 0

print("Auditing licenses...")

with open(input_file, mode='r', encoding='utf-8') as file_in, \
    open(output_file, mode='w', encoding='utf-8', newline='') as file_out:

    reader = csv.reader(file_in)
    writer = csv.writer(file_out)

    headers = next(reader)  # Read the header row
    writer.writerow(headers + ['Days_Inactive'])

    for row in reader:
        last_login_str = row[4]  # Assuming last login date is in the 5th column

        last_login_date :datetime = datetime.strptime(last_login_str, '%Y-%m-%d')

        difference = today - last_login_date

        if difference.days > max_inactive_days:
            # Add user to CSV file
            writer.writerow(row + [difference.days])
            print(f"[ACTION REQUIRED] User '{row[1]}' hasn't used {row[3]} in {difference.days} days. License needs to be revoked.")
            revoked_count += 1

print(f"Audit complete. {revoked_count} licenses marked for revocation.")
print(f"Details saved to '{output_file}'.")