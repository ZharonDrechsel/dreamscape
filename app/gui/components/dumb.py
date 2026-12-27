#     html_data = """
#     <html>
#         <head><title>Example</title></head>
#         <body>
#             <h1>Hello, <b>World!</b></h1>
#             <p>This is <a href="#">a link</a>.</p>
#             <script>console.log("hidden JS")</script>
#         </body>
#     </html>
#     """
#     plain_text = html_to_text(html_data)
#     print(plain_text)
# Output:


# Copy code
# Example Hello, World! This is a link.
# Alternative: Using html-text library
# If you want a ready-made solution that also handles whitespace and formatting better:

# Bash

# Copy code
# pip install html-text
# Python

# Copy code
# import html_text

# html_data = "<p>Hello <b>World</b>!</p>"
# plain_text = html_text.extract_text(html_data)
# print(plain_text)
# Output:


# Copy code
# Hello World!
# ✅ Best practice:

# Use BeautifulSoup for more control over parsing and cleaning.
# Use html-text for quick extraction with sensible defaults.
# If you want, I can also show you a version that reads HTML from a file or URL and extracts the text automatically.
# Do you want me to prepare that?

html_data = """
    <html>
        <head><title>Example</title></head>
        <body>
            <h1>Hello, <b>World!</b></h1>
            <p>This is <a href="#">a link</a>.</p>
            <script>console.log("hidden JS")</script>
        </body>
    </html>
    """

data = """
<html>
    <head>Primary account needed</head>
        <body>
        <ul>
            <li> Add your primary account</li>
            <li> Add your starting balances</li>
        </ul>
        </body>
</html>


"""

print(type(data))