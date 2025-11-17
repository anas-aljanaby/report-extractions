from paddleocr import PaddleOCR

ocr = PaddleOCR(use_angle_cls=True, lang='en')
result = ocr.ocr('end_report_25.pdf', cls=True)

for line in result[0]:
    print(line[1][0])  # Extracted text
