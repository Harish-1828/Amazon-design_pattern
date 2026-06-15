from datetime import datetime

def check_dates(date1_str, date2_str):
    date_format = "%b %d %Y"
    
    try:
        d1 = datetime.strptime(date1_str, date_format)
        d2 = datetime.strptime(date2_str, date_format)
    except ValueError:
        print("Invalid date format. Please use 'Mon DD YYYY' format.")
        return
    
    # Ensure d1 is the earlier date
    if d1 > d2:
        d1, d2 = d2, d1
        
    is_one_month = False
    is_less_than_one_month = False
    
    # Check if they are exactly 1 month apart
    if d1.day == d2.day:
        if d1.month == 12:
            if d2.month == 1 and d2.year == d1.year + 1:
                is_one_month = True
        else:
            if d2.month == d1.month + 1 and d2.year == d1.year:
                is_one_month = True
                
    # Check if they are less than 1 month apart
    if not is_one_month:
        if d1.year == d2.year and d1.month == d2.month:
            # Same month and year -> less than 1 month apart
            is_less_than_one_month = True
        elif d1.year == d2.year and d2.month == d1.month + 1:
            # Consecutive months, check if the day is smaller
            if d2.day < d1.day:
                is_less_than_one_month = True
        elif d1.month == 12 and d2.month == 1 and d2.year == d1.year + 1:
            # December to January next year, check if day is smaller
            if d2.day < d1.day:
                is_less_than_one_month = True

    if is_one_month:
        print(f'"{date1_str}" & "{date2_str}" are exactly 1 month apart')
    elif is_less_than_one_month:
        print(f'"{date1_str}" & "{date2_str}" are less than 1 month apart')
    else:
        print(f'"{date1_str}" & "{date2_str}" are more than 1 month apart')

if __name__ == "__main__":
    check_dates("June 06 2011", "July 06 2011")
    check_dates("Dec 15 2010", "Jan 15 2011")
    check_dates("Mar 01 2011", "Mar 25 2011")
    check_dates("May 10 2011", "Jul 10 2011")
