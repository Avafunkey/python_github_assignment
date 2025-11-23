# Study Time Tracker
# Asks for daily study hours and estimates weekly hours 

print("Welcome to my Python program!")

# Ask the user for daily hours
hours = input("How many hours did you study today? ")

# Convert input to float with basic error handling
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number (e.g., 2 or 2.5).")
    exit()

# Compute weekly estimate
weekly_hours = hours * 7

# Display the result clearly
print(f"If you study this amount daily, you will study about {weekly_hours} hours this week.")
