def limited_text(text):
    text = text.strip()
    if len(text)> 100:
        return text[:100],"..."
    else :
        return text
text = input("text: ")
print(limited_text(text))
