from PyPDF2 import PdfWriter
import os

merger = PdfWriter()
pdfs = []

n = int(input("Enter the number of PDFs to merge: "))

for i in range(n):
    filename = input(f"Enter PDF {i + 1} filename: ")

    if not filename.endswith(".pdf"):
        filename += ".pdf"

    if os.path.exists(filename):
        pdfs.append(filename)
    else:
        print(f"'{filename}' not found!")

if len(pdfs) < 2:
    print("At least 2 valid PDF files are required.")
    exit()

output = input("Enter output filename: ")

if output == "":
    output = "merged_pdf"

if not output.endswith(".pdf"):
    output += ".pdf"

os.makedirs("Output", exist_ok=True)
output = os.path.join("Output", output)

for pdf in pdfs:
    print(f"Adding {pdf}...")
    merger.append(pdf)

merger.write(output)
merger.close()

print(f"\nPDFs merged successfully!")
print(f"Saved as: {output}")