# def reverse_word(word):
#     reversed = ""
#     for letter in word:
#         reversed = letter + reversed
#     return reversed

# test =reverse_word("Zharon")

# print(test)


# n = 1012012
# my_map = {}

# while n > 0:
#     digit =  n % 10
#     n = n // 10
#     if digit not in my_map:
#         my_map[digit] = 1
#     else:
#         my_map[digit] +=1
    
# print (my_map)

# mine =  [[1], [2, 3], [4, 5, 6]]
# print(mine)
# print(mine[0])

# import requests
# from bs4 import BeautifulSoup


# # def get_google_doc_content(url):
# #     response = requests.get(url)
# #     soup = BeautifulSoup(response.text, 'html.parser')
# #     return soup.get_text(separator='\n')

# # get_google_doc_content("https://docs.google.com/document/u/0/d/e/2PACX-1vRMx5YQlZNa3ra8dYYxmv-QIQ3YJe8tbI3kqcuC7lQiZm-CSEznKfN_HYNSpoXcZIV3Y_O3YoUB1ecq/pub?pli=1")



# import requests
# from bs4 import BeautifulSoup

# def get_google_doc_content(url, output_file):
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, 'html.parser')
    
#     # Google Docs published pages often use this class for text blocks
#     content_blocks = soup.find_all('div', class_='doc-content')
    
#     if not content_blocks:
#         # Fallback: try grabbing all visible text
#         text = soup.get_text(separator='\n').strip()
    
#     # Extract and join text from each block
#     #return '\n'.join(block.get_text(strip=True) for block in content_blocks)

#     with open(output_file, 'w', encoding='utf-8') as f:
#         f.write(text)

# # Example usage
# doc_text = get_google_doc_content("https://docs.google.com/document/u/0/d/e/2PACX-1vRMx5YQlZNa3ra8dYYxmv-QIQ3YJe8tbI3kqcuC7lQiZm-CSEznKfN_HYNSpoXcZIV3Y_O3YoUB1ecq/pub?pli=1", 'test.txt')
# # print(doc_text)

import requests
from bs4 import BeautifulSoup

data = []

def get_google_doc_content(url, output_file):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Try to grab all visible text
    text = soup.get_text(separator='\n').strip()
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    
    
    # Write to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(text)

# Example usage
get_google_doc_content(
    "https://docs.google.com/document/d/e/2PACX-1vTER-wL5E8YC9pxDx43gk8eIds59GtUUk4nJo_ZWagbnrH0NFvMXIw6VWFLpf5tWTZIT9P9oLIoFJ6A/pub", 'output.txt'
)

grid = []

# with open('output.txt', 'r', encoding='utf-8') as file:
#     for row in file:
#         grid.append([char for char in row.strip()])
# with open('output.txt', 'r', encoding = 'utf-8') as file:
#     for row in file:
#         data.append(row.strip())

# print(data)

# # max_x = max(x for x, _, _ in data)
# # max_y = max(y for _, _, y in data)

# # # Create a grid filled with spaces
# # grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]

# # # Place characters in the grid
# # for x, char, y in data:
# #     grid[y][x] = char

# # # Print the grid
# # for row in grid:
# #     print(''.join(row))
# data = []

# Read and clean the file
with open('output.txt', 'r', encoding='utf-8') as file:
    for row in file:
        row = row.strip()
        if row:  # skip empty lines
            data.append(row)

# Step 1: Find where the actual data starts (first numeric value)
start_index = next(i for i, val in enumerate(data) if val.isdigit())

# Step 2: Extract triplets from the cleaned data
triplets = []
for i in range(start_index, len(data), 3):
    try:
        x = int(data[i])
        char = data[i + 1]
        y = int(data[i + 2])
        triplets.append((x, char, y))
    except (IndexError, ValueError):
        continue  # skip incomplete or malformed triplets

# Step 3: Build the grid
max_x = max(x for x, _, _ in triplets)
max_y = max(y for _, _, y in triplets)
grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]

for x, char, y in triplets:
    grid[y][x] = char

# Step 4: Print the grid
for row in reversed(grid):
    print(''.join(row))

# print(grid)



# import requests
# from bs4 import BeautifulSoup

# def print_character_grid_from_doc(url):
#     # Fetch and parse the document
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, 'html.parser')
#     text = soup.get_text(separator='\n').strip()

#     # Clean and extract relevant lines
#     lines = [line.strip() for line in text.split('\n') if line.strip()]
#     print(lines)
#     # Find where the actual data starts (first numeric value)
#     start_index = next(i for i, val in enumerate(lines) if val.isdigit())

#     # Convert flat list into (x, char, y) triplets
#     triplets = []
#     for i in range(start_index, len(lines), 3):
#         try:
#             x = int(lines[i])
#             char = lines[i + 1]
#             y = int(lines[i + 2])
#             triplets.append((x, char, y))
#         except (IndexError, ValueError):
#             continue  # Skip malformed entries

#     # Determine grid size
#     max_x = max(x for x, _, _ in triplets)
#     max_y = max(y for _, _, y in triplets)

#     # Build grid filled with spaces
#     grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]

#     # Place characters into grid
#     for x, char, y in triplets:
#         grid[y][x] = char

#     # Print grid from top to bottom
#     for row in reversed(grid):
#         print(''.join(row))
# print_character_grid_from_doc("https://docs.google.com/document/u/0/d/e/2PACX-1vRMx5YQlZNa3ra8dYYxmv-QIQ3YJe8tbI3kqcuC7lQiZm-CSEznKfN_HYNSpoXcZIV3Y_O3YoUB1ecq/pub?pli=1")
