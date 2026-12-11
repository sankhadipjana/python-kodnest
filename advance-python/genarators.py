# 1. Normal function returning multiple values as a tuple
def numbers():
    return 10, 20, 30


res = numbers()
print(res)  # (10, 20, 30)


# 2. Generator function using yield (pauses and resumes state)
def gnumbers():
    yield 10
    yield 20
    yield 30


res = gnumbers()
print(res)          # <generator object gnumbers at ...>
print(next(res))    # 10
print(next(res))    # 20
print(next(res))    # 30

# Iterating over a generator with a for loop
for val in gnumbers():
    print(val)


# 3. Generator function inside a loop
def count_nums():
    for i in range(1, 6):
        yield i


for num in count_nums():
    print(num)


# 4. Generator expression (lazy evaluation for large ranges)
numbers_gen = (i for i in range(1000000))
print(next(numbers_gen))  # 0
print(next(numbers_gen))  # 1


# 5. Generator yielding values from a list of dictionaries
def get_job_titles(jobs):
    for job in jobs:
        yield job["title"]


jobs = [
    {"title": "Python Developer"},
    {"title": "Java Developer"},
    {"title": "Data Analyst"},
    {"title": "Frontend Developer"},
]

for title in get_job_titles(jobs):
    print(title)