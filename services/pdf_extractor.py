"""Extract text content from PDF files."""
import PyPDF2
from pathlib import Path


def extract_text_from_pdf(pdf_path):
    """Extract all text from a PDF file.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        Extracted text as string
    """
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
    except Exception as e:
        print(f"Error extracting text from {pdf_path}: {e}")
        return ""


def load_resumes_from_folder(folder_path="resumes"):
    """Load all PDF resumes from a folder.
    
    Args:
        folder_path: Path to folder containing PDF resumes
        
    Returns:
        List of tuples (filename, extracted_text)
    """
    resumes = []
    folder = Path(folder_path)
    
    if not folder.exists():
        folder.mkdir(parents=True)
        print(f"Created {folder_path}/ folder. Please add PDF resumes there.")
        return resumes
    
    pdf_files = list(folder.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in {folder_path}/")
        return resumes
    
    for pdf_file in pdf_files:
        text = extract_text_from_pdf(pdf_file)
        if text:
            resumes.append((pdf_file.name, text))
            print(f"Loaded: {pdf_file.name}")
    
    return resumes
