# Simple Hydration Level Calculator
# Uses input(), type(), print(), variables, and basic math

# Get user input
water_input = input("How many ounces of water have you had today? ")

# Show what type of data input() returns
print("You entered:", water_input, "| Type:", type(water_input))

# Convert input to a number
water_oz = float(water_input)

# Assume ideal hydration is about 100 oz per day
ideal_oz = 100

# Calculate hydration level as a percentage
hydration = (water_oz / ideal_oz) * 100

# Make sure the percentage doesn’t go over 100
if hydration > 100:
    hydration = 100

# Round to 2 decimal places
hydration = round(hydration, 2)

# Print the result
print("\nCalculating your hydration level...")
print(f"You drank {water_oz} oz of water today.")
print(f"Hydration level: {hydration}% 💧")
