"""
Question 48: File Read and Write Operations
Write a Python program to read from and write to files.

Answer and Explanation:
File operations are essential for data persistence and processing.
"""

# Solution 1: Write text to file
def write_text_to_file(filename, content):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Successfully wrote to {filename}")
    except IOError as e:
        print(f"Error writing to file: {e}")

# Solution 2: Read entire file
def read_entire_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None
    except IOError as e:
        print(f"Error reading file: {e}")
        return None

# Solution 3: Read file line by line
def read_file_lines(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        return lines
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None
    except IOError as e:
        print(f"Error reading file: {e}")
        return None

# Solution 4: Append to file
def append_to_file(filename, content):
    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(content)
        print(f"Successfully appended to {filename}")
    except IOError as e:
        print(f"Error appending to file: {e}")

# Solution 5: Read and write binary files
def write_binary_file(filename, data):
    try:
        with open(filename, 'wb') as file:
            file.write(data)
        print(f"Successfully wrote binary data to {filename}")
    except IOError as e:
        print(f"Error writing binary file: {e}")

def read_binary_file(filename):
    try:
        with open(filename, 'rb') as file:
            data = file.read()
        return data
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None
    except IOError as e:
        print(f"Error reading binary file: {e}")
        return None

# Solution 6: Process CSV-like data
def write_csv_data(filename, data):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for row in data:
                file.write(','.join(str(item) for item in row) + '\n')
        print(f"Successfully wrote CSV data to {filename}")
    except IOError as e:
        print(f"Error writing CSV file: {e}")

def read_csv_data(filename):
    try:
        data = []
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                row = line.strip().split(',')
                data.append(row)
        return data
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None
    except IOError as e:
        print(f"Error reading CSV file: {e}")
        return None

# Test the functions
# Write text file
sample_text = """Hello, World!
This is a sample text file.
It contains multiple lines.
Python file operations are useful!"""

write_text_to_file("sample.txt", sample_text)

# Read entire file
content = read_entire_file("sample.txt")
print("File content:")
print(content)

# Read line by line
lines = read_file_lines("sample.txt")
print("\nFile lines:")
for i, line in enumerate(lines, 1):
    print(f"Line {i}: {line.strip()}")

# Append to file
append_text = "\nThis line was appended!"
append_to_file("sample.txt", append_text)

# Read updated file
updated_content = read_entire_file("sample.txt")
print("\nUpdated file content:")
print(updated_content)

# Write CSV data
csv_data = [
    ["Name", "Age", "City"],
    ["Alice", 25, "New York"],
    ["Bob", 30, "London"],
    ["Charlie", 35, "Paris"]
]

write_csv_data("data.csv", csv_data)

# Read CSV data
csv_content = read_csv_data("data.csv")
print("\nCSV data:")
for row in csv_content:
    print(row)

# Write binary data
binary_data = b"Hello, Binary World!"
write_binary_file("binary.bin", binary_data)

# Read binary data
binary_content = read_binary_file("binary.bin")
print(f"\nBinary data: {binary_content}")

"""
Explanation:
- 'with' statement ensures file is properly closed
- 'w' mode overwrites file, 'a' mode appends, 'r' mode reads
- 'b' mode handles binary data
- encoding='utf-8' handles Unicode characters properly
- .read() reads entire file, .readlines() reads all lines
- .write() writes string to file
- try-except handles file operation errors
- FileNotFoundError occurs when file doesn't exist
- IOError handles other file-related errors
- .strip() removes whitespace from strings
- .join() combines list elements with separator
"""
