import pandas as pd

# SERIES
data = [10, 20, 30, 40, 50]
s = pd.Series(data)

print("The full Series:")
print(s)

print("\nFirst element:", s[0])

print("\nElements from index 1 to 2:")
print(s[1:3])

print("\nData type:", s.dtype)

print("Shape:", s.shape, "\n")

student_data = {
    "Name": ['Alice', 'Bob', 'Charlie'],
    "Score": [85, 92, 78]
}

df = pd.DataFrame(student_data)
print(df)