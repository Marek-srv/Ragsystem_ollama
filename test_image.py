from utils.image_reader import extract_text_from_image


image_path = "uploads/mermaid-diagram.png"

text = extract_text_from_image(image_path)

print("\nEXTRACTED IMAGE TEXT:\n")
print(text)