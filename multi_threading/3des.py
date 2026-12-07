import time
from concurrent.futures import ThreadPoolExecutor


def download(filename):
  print("Downloading", filename)
  time.sleep(2)
  print("Completed", filename)


def square(n):
  return n * n


with ThreadPoolExecutor(max_workers=3) as executor:
  executor.submit(download, "file1")
  executor.submit(download, "file2")
  executor.submit(download, "file3")
  executor.submit(download, "file4")
  executor.submit(download, "file5")
  executor.submit(download, "file6")
  executor.submit(download, "file7")
  executor.submit(download, "file8")
  executor.submit(download, "file9")
  executor.submit(download, "file10")

  f1 = executor.submit(square, 4)
  f2 = executor.submit(square, 4)
  f3 = executor.submit(square, 4)
  f4 = executor.submit(square, 4)
  f5 = executor.submit(square, 4)
  f6 = executor.submit(square, 4)
  f7 = executor.submit(square, 4)
  f8 = executor.submit(square, 4)
  f9 = executor.submit(square, 4)

  print(f1.result())
  print(f2.result())

print("All tasks Completed")