numbers = [10, 20, 30, 40]

for num in numbers:
  print(num)

# Iterator
it = iter(numbers)
print(it)
try:
  print(next(it))  # 10
  print(next(it))  # 20
  print(next(it))  # 30
  print(next(it))  # 40

  print(next(it))

except StopIteration:
  print("There is no elements to iterator")