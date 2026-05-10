# Create file

file = open("sample.txt", "w")

file.write("10 20 30 40 50\n")
file.write("Python scripting is useful.\n")
file.write("Data processing with Python.\n")

file.close()

print("Data written to file successfully.\n")

# Read file
file = open("sample.txt", "r")
content = file.readlines()
file.close()

print("File Content:")
for line in content:
    print(line.strip())

# Count line and words
line_count = len(content)
word_count = 0

for line in content:
    words = line.split()
    word_count += len(words)

print("\nTotal Lines:", line_count)
print("Total Words:", word_count)

# Final output
numbers = list(map(int, content[0].split()))

total = sum(numbers)
average = total / len(numbers)
maximum = max(numbers)
minimum = min(numbers)

print("\nData Processing Results:")
print("Numbers:", numbers)
print("Sum:", total)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)