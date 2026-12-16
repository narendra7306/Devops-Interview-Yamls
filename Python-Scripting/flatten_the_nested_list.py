# Write a python script to flatten the nested list 

nested_list = [1, [2, 3], [4, [5, 6]], 7]

result = []

def flatten(data):
    for item in data:
        if isinstance(item, list):
            flatten(item)
        else:
            result.append(item)

flatten(nested_list)

print(result)
