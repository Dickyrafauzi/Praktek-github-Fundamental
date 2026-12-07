pi = 3.14
def get_circle_area(radius=None, diameter=None):
    if radius is not None:
        return pi * radius ** 2
    elif diameter is not None:
        radius = diameter / 2
        return pi * radius ** 2
    return None
print(get_circle_area(radius=7))
print(get_circle_area(diameter=7))

def convert_temperature(temperature, unit):
    if unit == "C":
        result = (temperature * 9 / 5) + 32
    elif unit == "F":
        result = (temperature - 32) * 5 / 9

    return result
print(f"Suhu 20°C dikonversi = {convert_temperature(20, 'C')}°F")
print(f"68°F dikonversi = {convert_temperature(68, 'F')}°C")