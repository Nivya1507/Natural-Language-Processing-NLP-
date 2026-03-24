import re

text = "Contact me at 9876543210 or mail me at test@gmail.com"

phone = re.search(r"\d{10}", text)
words = re.findall(r"\bm\w+", text)

if phone:
    print("Phone Number:", phone.group())

print("Words starting with m:", words)
