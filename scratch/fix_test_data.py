import re

filepath = "generate_test_data.py"
with open(filepath, "r", encoding="utf-8") as f:
    text = f.read()

# Replace +1-555-XXXX with +1-555-555-XXXX to make them valid 10-digit phone numbers
text_updated = re.sub(r'"phone": "\+1-555-(\d{4})"', r'"phone": "+1-555-555-\1"', text)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(text_updated)

print("Successfully updated phone numbers in generate_test_data.py!")
