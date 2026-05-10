

data_string = "91007#Ahmad Said#50.0 78.5 73.2 60.5 12.0 12.0 58.0 58.0"

print(data_string)
print(data_string.strip().split("#"))
data_string = data_string.strip().split("#")
print(data_string[2].split())