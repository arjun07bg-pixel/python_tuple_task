
# # Activity 1: Tuples Basics

# fruits = ("apple", "banana", "cherry", "mango", "banana")
# lenth = len(fruits)
# print("Lenth of fruits tuple: ", lenth)

# index_banana = fruits.index("banana")
# print("Index of first 'Banana':", index_banana)

# print("Original fruits tuple:", fruits)
# replace = list(fruits)
# replace[2] = "grape"
# fruits = tuple(replace)
# print("Modified fruits tuple:", fruits)
    
# fruits_list = list(fruits)
# fruits_list[2] = "grape"
# fruits = tuple(fruits_list)
# print("Modified tuple:", fruits)


# Activity 2: Tuples Grouping

# colors = ("red", "green", "blue")
# shapes = ("circle", "sqare", "triangle")

# art = colors + shapes
# print("combined tuple:", art)

# repeated_colors = colors * 3
# print("Repeated colors:", repeated_colors)

# middle_index = len(art) // 2
# print("Middle element in art?:", art[middle_index])

# exists = "square" in art
# print("Is 'square' in art?:", exists)


# Activity 3: tuple operators

# marks = (78, 85, 69, 90, 85)

# print("Highest mark:", max(marks))
# print("Lowest mark:", min(marks))

# print("Occurrences of 85:", marks.count(85))

# average = sum(marks) / len(marks)
# print("Average marks:", average)


# Activity 4: Rainfall Data

# monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)


# total_rainfall = sum(monthly_rainfall)
# print("Total annual rainfall:", total_rainfall, "mm")


# average_rainfall = total_rainfall / len(monthly_rainfall)
# print("Average monthly rainfall:", average_rainfall, "mm")


# monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)

# months_with_120 = []  # empty list to store months

# for i in range(len(monthly_rainfall)):   
#     if monthly_rainfall[i] == 120:       
#         months_with_120.append(i + 1)    

# print("Months with 120mm rainfall:", months_with_120)


# print("Highest rainfall:", max(monthly_rainfall))
# print("Lowest rainfall:", min(monthly_rainfall))














