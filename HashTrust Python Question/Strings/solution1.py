str1 = "harshit"

# Simple slicing operation
# str1 = str1[::-1]
# print(str1)

# Loop Method
# reverser_string = ""
# for char in str1:
#     reverser_string = char + reverser_string 
    
# print(reverser_string)

# List comprehension 
rev = "".join([str1[i] for i in range(len(str1) - 1, -1, -1)])
print(rev)
    