from PyPDF2 import PdfMerger

pdfFile = ["C:/Users/ALif/Downloads/QrReport.pdf", "C:/Users/ALif/Downloads/document.pdf"]
margePdf = PdfMerger()
for pdf in pdfFile:
    margePdf.append(pdf)

margePdf.write("C:/Users/ALif/Downloads/pythonMarze.pdf")
print("Pdf Created Successfully")
margePdf.close()