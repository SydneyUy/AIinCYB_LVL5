'''
password expiry checker:

the user will input the user ID

program get last checked password, 
and date time now

return 
expired, vaild  or expiring soon 
and with next expiry date

FUNCTIONS
read_list (self explanitory)
expiry_status (get last checked from csv and with that check expiry and next expiry date.)

'''

import datetime

import csv  
from datetime import date, timedelta, datetime

def read_dictionary(filename):
 users = {}
 with open(filename, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        next(reader)
        for row in reader:
            users[row['user_id']] = row['last_change_date']
 return users

def check_expiry(last_change, EXPIRY_DAYS = 90, WARNING_DAYS = 10):
    """Return status, days_left, expiry_date."""
    changed = datetime.strptime(last_change, "%Y-%m-%d").date()
    expiry_date = changed + timedelta(days=EXPIRY_DAYS)
    days_left = (expiry_date - date.today()).days

    if days_left < 0:
        status = "Expired"
    elif days_left <= WARNING_DAYS:
        status = "Expiring soon"
    else:
        status = "Valid"

    return status, days_left, expiry_date

def main():
    filename = 'Userinfo.csv'
    file_read = read_dictionary(filename)

    print('Dataset used is only a sample data, and not real user data. Only used for testing purposes.')

    user_id = input("Enter User ID (press Q to exit): ")
    while user_id.lower() != 'q':
       user_id = input("Enter User ID (press Q to exit): ")
       
       status, days_left, expiry = check_expiry(file_read[user_id])
       print(f"\nUser ID: {user_id}")
       print(f"Status: {status}")
       print(f"Next expiry date: {expiry}\n")
    if user_id not in file_read:
            print("User not found.\n")
    if user_id.lower() == 'q':
            print("Ending program.")
        



if __name__ == "__main__":
    main()