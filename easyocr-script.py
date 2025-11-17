import easyocr

reader = easyocr.Reader(['en'])
text = reader.readtext('', detail=0)
print("\n".join(text))