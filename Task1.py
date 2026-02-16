import os
from datetime import datetime, timedelta
import calendar

date_str = input("Enter a date in DD-MM-YYYY format (e.g., 23-07-2025): ")
# try except handle error .
try:
    ## strptime is convert string date to date object
    date_obj = datetime.strptime(date_str, "%d-%m-%Y").date()
except ValueError:
    # exicute when error occure
    print("Invalid format. Please follow the DD-MM-YYYY format exactly.")

end_date_obj = datetime(date_obj.year, 12, 31).date()
parent_directory = "C:/Users/vishal.kushvanshi/PycharmProjects/osModule/Task1-folder/"
print("before while : ", date_obj)
while date_obj <= end_date_obj:
    # strftime conver object to string date.
    date_str = date_obj.strftime("%d-%m-%Y")
    print("str date : ", date_str)
    # get full path with folder name
    full_path = os.path.join(parent_directory, date_str)
    # create new direcrory when folder not exist otherwise exist_ok=True is handel not retune error
    os.makedirs(full_path, exist_ok=True)
    extensions = ['.txt', '.html', '.java', '.js']
    for ext in extensions:
        # get number of days using monthrange return index 0 --> weekday index 1--> number of days in month
        days_in_month = calendar.monthrange(date_obj.year, date_obj.month)[1]
        current_day = date_obj.day
        current_month = date_obj.month
        current_year = date_obj.year
        date_different  = days_in_month - current_day + 1
        # get file path
        file_path = os.path.join(full_path, f"{date_different}-{current_month}-{current_year}{ext}")
        # this code is create new file then open and close file write formate
        with open(file_path, 'w') as f:
            f.write(f"File created inside: {full_path}")
    date_obj += timedelta(days=1)

