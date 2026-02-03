import calendar 


def show_calender():
    year=int(input("Enter year: "))
    month=input("Enter month: ")

    if month.isdigit():
        month=int(month)
    else:
        month = list(calendar.month_name).index(month.capitalize())


    print("\ncalendar\n")
    print(calendar.month(year,month))

show_calender()