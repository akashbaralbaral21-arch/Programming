# Objective: Write validated access.

# Tools: Python 3 and any editor or terminal

# Create Temperature with a private __celsius.
# Add get_temperature() and set_temperature() accepting only -273.15 to 1000.
# Test a valid, a too-low and a too-high value.
# Expected result: Valid stored; out-of-range rejected.


class Temperature:
    def __init__(self, celsius):
        if -273.15 <= celsius <= 1000:
            self.__celsius = celsius
        else:
            raise ValueError("Temperature out of range")

    def get_temperature(self):
        return self.__celsius

    def set_temperature(self, value):
        if -273.15 <= value <= 1000:
            self.__celsius = value
        else:
            print("Invalid temperature")


T = Temperature(100)

print(T.get_temperature())

T.set_temperature(-300)
print(T.get_temperature())

T.set_temperature(1500)
print(T.get_temperature())

T.set_temperature(200)
print(T.get_temperature())

    
            
            