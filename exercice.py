def myfunc(n):
  return abs(n - 50)

fruits = ['orange', 'Mango', 'Kiwi', 'pineapple', 'banana']
numbers = [100, 50, 65, 82, 23]

merge_fruits_numbers = list(fruits)
merge_fruits_numbers.extend(numbers)

print(isinstance(merge_fruits_numbers, list))
