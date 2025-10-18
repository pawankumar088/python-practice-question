"""
Question 49: Process File Lines
Write a Python program to process lines in a file (filter, transform, etc.).

Answer and Explanation:
Processing file lines involves reading, filtering, and transforming text data.
"""

# Solution 1: Filter lines containing specific text
def filter_lines_containing(filename, search_text):
    try:
        matching_lines = []
        with open(filename, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                if search_text.lower() in line.lower():
                    matching_lines.append((line_num, line.strip()))
        return matching_lines
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None
    except IOError as e:
        print(f"Error reading file: {e}")
        return None

# Solution 2: Count lines, words, and characters
def count_file_stats(filename):
    try:
        lines = 0
        words = 0
        characters = 0
        
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                lines += 1
                characters += len(line)
                words += len(line.split())
        
        return {"lines": lines, "words": words, "characters": characters}
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None
    except IOError as e:
        print(f"Error reading file: {e}")
        return None

# Solution 3: Remove empty lines
def remove_empty_lines(input_filename, output_filename):
    try:
        with open(input_filename, 'r', encoding='utf-8') as infile:
            with open(output_filename, 'w', encoding='utf-8') as outfile:
                for line in infile:
                    if line.strip():  # Only write non-empty lines
                        outfile.write(line)
        print(f"Empty lines removed. Output saved to {output_filename}")
    except FileNotFoundError:
        print(f"File {input_filename} not found")
    except IOError as e:
        print(f"Error processing file: {e}")

# Solution 4: Convert to uppercase
def convert_to_uppercase(input_filename, output_filename):
    try:
        with open(input_filename, 'r', encoding='utf-8') as infile:
            with open(output_filename, 'w', encoding='utf-8') as outfile:
                for line in infile:
                    outfile.write(line.upper())
        print(f"File converted to uppercase. Output saved to {output_filename}")
    except FileNotFoundError:
        print(f"File {input_filename} not found")
    except IOError as e:
        print(f"Error processing file: {e}")

# Solution 5: Extract specific columns (CSV-like)
def extract_columns(input_filename, output_filename, columns):
    try:
        with open(input_filename, 'r', encoding='utf-8') as infile:
            with open(output_filename, 'w', encoding='utf-8') as outfile:
                for line in infile:
                    fields = line.strip().split(',')
                    selected_fields = [fields[i] for i in columns if i < len(fields)]
                    outfile.write(','.join(selected_fields) + '\n')
        print(f"Columns extracted. Output saved to {output_filename}")
    except FileNotFoundError:
        print(f"File {input_filename} not found")
    except IOError as e:
        print(f"Error processing file: {e}")

# Solution 6: Find and replace text
def find_replace_in_file(input_filename, output_filename, old_text, new_text):
    try:
        with open(input_filename, 'r', encoding='utf-8') as infile:
            with open(output_filename, 'w', encoding='utf-8') as outfile:
                for line in infile:
                    modified_line = line.replace(old_text, new_text)
                    outfile.write(modified_line)
        print(f"Text replaced. Output saved to {output_filename}")
    except FileNotFoundError:
        print(f"File {input_filename} not found")
    except IOError as e:
        print(f"Error processing file: {e}")

# Solution 7: Sort lines
def sort_file_lines(input_filename, output_filename):
    try:
        with open(input_filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        
        lines.sort()
        
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.writelines(lines)
        print(f"Lines sorted. Output saved to {output_filename}")
    except FileNotFoundError:
        print(f"File {input_filename} not found")
    except IOError as e:
        print(f"Error processing file: {e}")

# Create a sample file for testing
sample_content = """apple
banana
cherry
date
elderberry
fig
grape
honeydew
"""

with open("fruits.txt", 'w', encoding='utf-8') as file:
    file.write(sample_content)

# Test the functions
print("Testing file line processing functions:")

# Filter lines containing 'a'
matching = filter_lines_containing("fruits.txt", "a")
print(f"\nLines containing 'a': {matching}")

# Count file statistics
stats = count_file_stats("fruits.txt")
print(f"\nFile statistics: {stats}")

# Remove empty lines
remove_empty_lines("fruits.txt", "fruits_no_empty.txt")

# Convert to uppercase
convert_to_uppercase("fruits.txt", "fruits_upper.txt")

# Create CSV file for column extraction
csv_content = """Name,Age,City,Country
Alice,25,New York,USA
Bob,30,London,UK
Charlie,35,Paris,France
"""

with open("people.csv", 'w', encoding='utf-8') as file:
    file.write(csv_content)

# Extract specific columns (Name and City)
extract_columns("people.csv", "names_cities.csv", [0, 2])

# Find and replace
find_replace_in_file("fruits.txt", "fruits_replaced.txt", "a", "X")

# Sort lines
sort_file_lines("fruits.txt", "fruits_sorted.txt")

# Display results
print("\nOriginal file:")
with open("fruits.txt", 'r') as file:
    print(file.read())

print("Sorted file:")
with open("fruits_sorted.txt", 'r') as file:
    print(file.read())

"""
Explanation:
- enumerate() provides line numbers along with content
- .strip() removes leading/trailing whitespace
- .split() splits string into list of words
- .upper() converts string to uppercase
- .replace() replaces all occurrences of text
- .sort() sorts list in place
- .writelines() writes list of strings to file
- List comprehension filters and selects elements
- Multiple file operations can be chained together
- Error handling ensures program doesn't crash on file issues
"""
