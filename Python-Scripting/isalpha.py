# Write a python script to print only alphabetic characters from a string 
# which contains different types of characters

text = "this !@#$ is <>? a #$%^&123 devops *())&^ Interview {}|[]"

result = ""

for char in text:
    if char.isalpha():
        result += char

print(result)

