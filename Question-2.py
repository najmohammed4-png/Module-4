dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}


def merge(d1, d2):
    return {**d1, **d2}


merged = merge(dict1, dict2)
print("dict1:", dict1)
print("dict2:", dict2)
print("Merged dictionary:", merged)
