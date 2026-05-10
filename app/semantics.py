
from datetime import date, datetime



def float_context(float_entry):
    amount_failed = False
    try:
        return float(float_entry), amount_failed
    except ValueError:
        amount_failed = True
        return None, amount_failed
    

    
def integer_context(num_entry):
    num_failed = False
    try:
        return int(num_entry), num_failed
    except ValueError:
        num_failed = True
        return None, num_failed
    
    
    
def date_context(date_str):
    message = "The date is improperly formated. Please enter\n     mm/dd/yyyy"
    date_failed = False
    if date_str:
        try:
            print('printing the date format check......')
            date_str = datetime.strptime(date_str, '%m/%d/%Y')
            date_str = date_str.date()
            return date_str, date_failed
        except ValueError:
            print('an error has occured with the date format...')
            print(f"returning The date is improperly formated. Please enter\n     mm/dd/yyyy")
            date_failed = True
            return None, date_failed
    else:
        date_failed = True
        return None, date_failed
    

def validate_context(files: dict, folder: str, index = 0):
    try:
        return files[folder][index]
    except IndexError:
        return None

def account_context(files: dict, folder: str, index = 0):
    try:
        return files[folder][index]
    except IndexError:
        return None

