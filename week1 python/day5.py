# exception handling and file handling are covered

#1 try-except
try:
    
    even_numbers = [2,4,6,8]
    print(even_numbers[5])

except ZeroDivisionError:
    print("Denominator cannot be 0.")
    
except IndexError:
    print("Index Out of Bound.")

#2 finally
try:
    numerator = 10
    denominator = 0

    result = numerator/denominator

    print(result)
except:
    print("Error: Denominator cannot be 0.")
    
finally:
    print("This is finally block.")


#3 file reading
import os
f = open("filehandling.txt")
print(f.read())

#4 using with statement
with open("filehandling.txt") as f:
  print(f.read())

#5 appending in a file
with open("filehandling.txt", "a") as f:
  f.write("This is a new line.\n")
  f.write("This is another line.\n")

#open and read the file after the overwriting:
with open("filehandling.txt") as f:
  print(f.read())