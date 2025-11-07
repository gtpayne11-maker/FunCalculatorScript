# Simple Class Attendance Tracker - Simplified Version

print("Welcome to the Weekly Attendance Tracker!\n")

total_days = 5
days_attended = 0

# Streamlined Input Validation: Only accepts a whole number between 0 and 5.
while True:
    attended_input = input(f"How many days did you attend class this week (0–{total_days})? ")
    
    try:
        days_attended = int(attended_input)
        
        # Check if the input is within the valid range (0 to 5)
        if 0 <= days_attended <= total_days:
            break # Valid input, exit loop
        else:
            print(f"⚠️ Must be a whole number between 0 and {total_days}.")
    
    except ValueError:
        # Catch errors for non-numeric input (text, decimals)
        print("⚠️ Invalid input. Please enter a whole number.")

# Calculate attendance percentage
attendance = (days_attended / total_days) * 100

# Round to 1 decimal place
attendance = round(attendance, 1)

# Print the result
print("\n--- Weekly Attendance Report ---")
print(f"Days attended: {days_attended} / {total_days}")
print(f"Attendance rate: {attendance}% 🎓")

# Add a simple performance message
if attendance == 100:
    print("Result: Perfect attendance! You crushed it! 🎉")
elif attendance >= 80:
    print("Result: Excellent work! Keep showing up. 👍")
else:
    print("Result: Let's aim to boost that attendance next week. 📈")
