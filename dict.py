# dict.py
# This file demonstrates Python dictionaries.
# A dictionary stores key:value pairs and is mutable.
# Example:
#   student = {"name": "Bharath", "age": 20}
#   print(student["name"])  # Bharath
#   print(student.get("grade", "N/A"))

data = {
    "name": "Bharath",
    "phone": 12345678,
    "marks": {
        "chem": 35,
        "phy": 65
    },
    "email": "rr@gamilcom"
}

data["phone"] = 9077654
# print(data)
# print(data["password"])  # raises KeyError if key is missing
# print(data.get("password"))  # returns None if key is missing
# print(data.items())  # view all key/value pairs

# data.setdefault("name", "reddy")  # keeps existing value if key exists
print(data)
print(data.keys())
print(data.values())
print(data.pop("name"))
print(data.popitem())
print(data.clear())
