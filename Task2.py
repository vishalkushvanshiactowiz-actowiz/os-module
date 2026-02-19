
import os
from datetime import datetime, date
from os import listdir

def create_folder_move_file(user_year_input):
    source_folder_path = 'C:/Users/vishal.kushvanshi/PycharmProjects/osModule/Task1-folder'
    destination_folder_path = 'C:/Users/vishal.kushvanshi/PycharmProjects/osModule/Task2-folder'
    #get current date
    current_date = date.today()
    for source_folder in listdir(source_folder_path):
        # conver string date to object date (date, format =which formate string date is provide)
        source_folder_date_obj = datetime.strptime(source_folder, "%d-%m-%Y").date()
        if source_folder_date_obj >= current_date:
            # change year in date object
            change_folder_name = source_folder_date_obj.replace(year=user_year_input)
            # conver object date to string date (date, format =which formate you want object convert)
            change_folder_name_str = datetime.strftime(change_folder_name, "%d-%m-%Y")
            # it is join two path
            destination_date_folder_path = os.path.join(destination_folder_path,change_folder_name_str)
            #this is make directory if not exist otherwise exist_ok=True is protect to raise error
            os.makedirs(destination_date_folder_path, exist_ok=True)
            source_date_folder_path = source_folder_path + "/" + source_folder
            for source_file in listdir(source_date_folder_path):
                source_file_path =  source_date_folder_path + "/" + source_file
                destination_file_path = destination_date_folder_path + "/" + source_file
                # os.rename this rename is cut and past file source to destination using file name
                os.rename(source_file_path,destination_file_path)
    return f"file is move successfully ."

def remove_file():
    destination_folder_path = 'C:/Users/vishal.kushvanshi/PycharmProjects/osModule/Task2-folder'
    # listdir this is return list of folder or file which path is provide.
    for folder_name in listdir(destination_folder_path):
        destination_date_folder_path = os.path.join(destination_folder_path,folder_name)
        for file_name in listdir(destination_date_folder_path):
            # this is check condition file name end with .py , .js or not
            if file_name.endswith(".py") or file_name.endswith(".js"):
                file_path = destination_date_folder_path + "/" + file_name
                # this is remove those file which file is proide 
                os.remove(file_path)
    return ".js and .py file remove successfully"

user_year_input = int(input("Enter year now: "))
result = create_folder_move_file(user_year_input)
print(result)
result_remove_file = remove_file()
print(result_remove_file)
