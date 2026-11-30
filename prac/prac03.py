class_a = [1, 2, 3, 4, 5, 5]
class_b = [3, 4, 5, 6, 7, 7]

class_a = set(class_a)
class_b = set(class_b)

print(sorted(class_a&class_b))