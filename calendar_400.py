"""
400 Years Calendar
==================
Displays a complete calendar for any year from 1 to 400 (or any range).
"""

import os

MONTH_NAMES = [
    "", "January", "February", "March", "April",
    "May", "June", "July", "August", "September",
    "October", "November", "December"
]

DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DAYS_IN_MONTH = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def days_in_month(month, year):
    if month == 2 and is_leap_year(year):
        return 29
    return DAYS_IN_MONTH[month]

def day_of_week(day, month, year):
    if month < 3:
        month += 12
        year -= 1
    k = year % 100
    j = year // 100
    h = (day + (13 * (month + 1)) // 5 + k +
         k // 4 + j // 4 - 2 * j) % 7
    return (h + 5) % 7

def first_day_of_month(month, year):
    return day_of_week(1, month, year)

def print_month(month, year):
    header = f"  {MONTH_NAMES[month]} {year}  "
    print(header.center(22))
    print("  ".join(DAY_NAMES))
    first = first_day_of_month(month, year)
    total_days = days_in_month(month, year)
    week = ["  "] * first
    for day in range(1, total_days + 1):
        week.append(f"{day:2}")
        if len(week) == 7:
            print("  ".join(week))
            week = []
    if week:
        week += ["  "] * (7 - len(week))
        print("  ".join(week))
    print()

def print_year(year):
    title = f"{'─' * 8}  CALENDAR FOR YEAR {year}  {'─' * 8}"
    print(title)
    leap_tag = " ✦ Leap Year" if is_leap_year(year) else ""
    print(f"  Gregorian Calendar{leap_tag}\n")
    for month in range(1, 13):
        print_month(month, year)

def list_leap_years(start, end):
    return [y for y in range(start, end + 1) if is_leap_year(y)]

def count_days_in_year(year):
    return 366 if is_leap_year(year) else 365

def day_of_year(day, month, year):
    return sum(days_in_month(m, year) for m in range(1, month)) + day

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def menu():
    while True:
        clear()
        print("╔══════════════════════════════════╗")
        print("║     400 YEARS CALENDAR SYSTEM    ║")
        print("╠══════════════════════════════════╣")
        print("║  1. View Calendar for a Year      ║")
        print("║  2. View a Specific Month         ║")
        print("║  3. View Calendar Range           ║")
        print("║  4. Check if Year is Leap Year    ║")
        print("║  5. List Leap Years in Range      ║")
        print("║  6. Find Day of a Date            ║")
        print("║  7. Day of Year Number            ║")
        print("║  0. Exit                          ║")
        print("╚══════════════════════════════════╝")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            year = int(input("Enter year (1-400): "))
            clear()
            print_year(year)
        elif choice == "2":
            year = int(input("Enter year: "))
            month = int(input("Enter month (1-12): "))
            clear()
            print_month(month, year)
        elif choice == "3":
            start = int(input("Start year: "))
            end = int(input("End year: "))
            clear()
            for y in range(start, end + 1):
                print_year(y)
        elif choice == "4":
            year = int(input("Enter year: "))
            result = "✦ LEAP YEAR" if is_leap_year(year) else "✗ Not a Leap Year"
            print(f"\nYear {year}: {result}")
        elif choice == "5":
            start = int(input("Start year: "))
            end = int(input("End year: "))
            leaps = list_leap_years(start, end)
            print(f"\nLeap years ({len(leaps)} total):")
            print(leaps)
        elif choice == "6":
            d = int(input("Day: "))
            m = int(input("Month: "))
            y = int(input("Year: "))
            idx = day_of_week(d, m, y)
            full_days = ["Monday","Tuesday","Wednesday",
                         "Thursday","Friday","Saturday","Sunday"]
            print(f"\n{d}/{m}/{y} falls on: {full_days[idx]}")
        elif choice == "7":
            d = int(input("Day: "))
            m = int(input("Month: "))
            y = int(input("Year: "))
            print(f"\nDay number: {day_of_year(d, m, y)}")
        elif choice == "0":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice.")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    menu()