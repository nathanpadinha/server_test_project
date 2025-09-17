from pypdf import PdfReader
import PyPDF2
import docx2txt

def FindFileType(file):
    fileType = file[file.rfind(".") + 1:]
    return fileType

def ConvertDocx(file):
    fileConents = docx2txt.process(file)
    return fileConents

def GetPdfPageNum(file):
    pdfReader = PyPDF2.PdfReader (file)
    totalPages = len (pdfReader.pages)    
    return (totalPages)

def ConvertPdf(file):
    pageNum = GetPdfPageNum(file)
    reader = PdfReader(file)
    for i in range(pageNum):
        page = reader.pages[i]
        fileConents += page.extract_text()
    
def ConvertTxt(file):
    text = open(file)
    fileConents = text.read()   
    return fileConents

def ConvertToString(file):
    fileType = FindFileType(file)
    match fileType:
        case "pdf":
            fileContents = ConvertPdf(file)
        case "docx":
            fileContents = ConvertDocx(file)
        case "txt":
            fileContents = ConvertTxt(file)
        case _:
            print("File type not supported")
    return fileContents