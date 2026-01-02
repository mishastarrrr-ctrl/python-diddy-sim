from datetime import datetime

yearBorn = input("Enter the year you were born:")
monthBorn = input("Enter the month you were born (1-12):")
dayBorn = input("Enter the day you were born (1-31):")
hourBorn = input("Enter the hour you were born (0-23):")
minuteBorn = input("Enter the minute you were born (0-59):")
currentYear = datetime.now().year
currentMonth = datetime.now().month
currentDay = datetime.now().day
currentHour = datetime.now().hour
currentMinute = datetime.now().minute
years=int(yearBorn)- currentYear
months=int(monthBorn)- currentMonth
days=int(dayBorn)- currentDay
hours=int(hourBorn)- currentHour
minutes=int(minuteBorn)- currentMinute
print("You are", abs(years), "years", abs(months), "months", abs(days), "days", abs(hours), "hours and", abs(minutes), "minutes old. Cool!")
