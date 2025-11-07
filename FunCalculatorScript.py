import math

## 🚀 Fun Level Calculator

# Input Validation Loop: Ensures the user enters a non-negative whole number
while True:
    shots_input = input("How many shots have you taken? ")
    try:
        shots = int(shots_input)
        if shots < 0:
            print("Shots cannot be negative. Please enter a positive whole number.")
            continue # Loop back and ask again
        
        # Valid input received, break the loop
        break 
    except ValueError:
        # Catch errors if the input isn't convertible to an integer (e.g., text, decimal)
        print("⚠️ Invalid input. Please enter a positive whole number.")


# Define the fun function based on the number of shots
if shots <= 15:
    # Phase 1: Exponential growth up to 15 shots (approaching 100)
    fun = 100 * (1 - math.exp(-0.3 * shots))
else:
    # Phase 2: After 15 shots, fun drops exponentially from a high level
    # The starting point for the drop is the value calculated at 15 shots (~98.88)
    # The original formula implicitly sets the peak at shots=15 and drops from there.
    # The formula below ensures a continuous drop:
    fun = 100 * math.exp(-0.2 * (shots - 15))


# Round and constrain fun level
fun = round(fun, 2)
if fun < 0:
    fun = 0
elif fun > 100:
    fun = 100

# Print result
print("\nCalculating your fun level...")
print(f"Shots taken: {shots}")
print(f"Fun level: {fun}% 🎉")
