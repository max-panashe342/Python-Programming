"""
Dictionary
Dictionaries are used to store data values in key:value pairs.

A dictionary is a collection which is ordered*, changeable and do not allow duplicates.

As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

Dictionaries are written with curly brackets, and have keys and values:
"""

person = {
    "name":"Panashe",
    "age":23,
    "profession":"AI Engineer",
    "age":24
}

print(person)
print(person["name"])
print(person["age"])
print(person["profession"])