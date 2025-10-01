# ===== TASK 3: Temperature Converter =====
# Create a custom TemperatureError exception
# The function should convert Celsius to Fahrenheit and raise TemperatureError if:
# - Temperature is below absolute zero (-273.15°C)
# - Temperature is above the surface of the sun (5500°C)
# If input is not a number, raise ValueError with message "Error: invalid temperature"
# Keep asking until a valid temperature is entered

print("=== Task 3: Temperature Converter ===")
print("Enter temperature in Celsius (must be between -273.15°C and 5500°C)\n")

class TemperatureError(Exception):
    pass

def convert_temperature(prompt):
    flag=True
    while flag:    
        try:
            temperature=input(prompt)
            if float(temperature) < -273.15: 
                raise TemperatureError
            elif float(temperature) > 5500:
                raise TemperatureError
            else:
                flag=False
                return temperature
    
        except ValueError:
            print("Error: invalid temperature")
        except TemperatureError:
            print("Error: Temperature out of range")    
        except Exception:
            print("Oops! Something happened")    


celsius = convert_temperature("Enter temperature in Celsius: ")
fahrenheit = (float(celsius) * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")
print()