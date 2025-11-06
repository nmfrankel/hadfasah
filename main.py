import fitz
import numpy as np
from PIL import Image
import pytesseract


def convertPdfToImg(pdfPage, zoom):
	"""Converts a PDF page to an image"""
	mat = fitz.Matrix(zoom, zoom)
	pixmap = pdfPage.get_pixmap(matrix=mat)
	img_data = np.frombuffer(pixmap.samples, dtype=np.uint8).reshape(pixmap.height, pixmap.width, 3)
	return img_data

def main():
	# open pdf using fitz
	doc = fitz.open("sample.pdf")
	for page_num in range(len(doc)):
		page = doc.load_page(page_num)
		img = convertPdfToImg(page, 8)
		
		pil_img = Image.fromarray(img)
		text = pytesseract.image_to_string(pil_img, lang='heb')
		# print(f"Page {page_num + 1} Text:\n{text}\n")
		print(f"Page {page_num + 1}\n")

		with open(f"page_{page_num + 1}_text.txt", "w", encoding="utf-8") as text_file:
			text_file.write(text)

if __name__ == "__main__":
    main()