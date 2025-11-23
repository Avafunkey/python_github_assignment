print("Welcome to my Python program!")

hours = input("How many hours did you study today? ")

try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number (e.g., 2 or 2.5).")
    exit()

weekly_hours = hours * 7
print(f"If you study this amount daily, you will study about {weekly_hours} hours this week.")
