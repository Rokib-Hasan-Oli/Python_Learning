# You cna also create if elif ladder using multiple conditions of elif.
# For understanding solve this question
# take the input of temperature in celsiusX
# Below 0°C → "Freezing Cold ❄️"
# 0°C to 10°C → "Very Cold 🥶"
# 10°C to 20°C → "Cold 🧥"
# 20°C to 30°C → "Pleasant 💭"
# 30°C to 40°C → "Hot 🔥"
# Above 40°C → "Very Hot 🌋"

celsiusX= float(input("Enter the temperature in celsius : "))

if (celsiusX<0):
    print('Below 0°C → "Freezing Cold ❄️"')
elif (celsiusX>=0 and celsiusX<=10):
    print('0°C to 10°C → "Very Cold 🥶"')
elif (celsiusX>=10 and celsiusX<=20):
    print('10°C to 20°C → "Cold 🧥"')
elif (celsiusX>=20 and celsiusX<=30):
    print('20°C to 30°C → "Pleasant 💭"')
elif (celsiusX>=30 and celsiusX<=40):
    print('30°C to 40°C → "Hot 🔥"')
else:
    print('Above 40°C → "Very Hot 🌋"')
    