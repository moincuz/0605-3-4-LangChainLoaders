from langchain_community.document_loaders import UnstructuredImageLoader
from langchain_unstructured import UnstructuredLoader
from pathlib import Path
import os

def load_with_ocr(file_path):
    """
    Load documents with OCR support for images and PDFs containing images
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        print(f"File not found: {file_path}")
        return []
    
    # Check file extension
    if file_path.suffix.lower() in ['.jpg', '.jpeg', '.png', '.tiff', '.bmp']:
        # For image files, use UnstructuredImageLoader with OCR
        loader = UnstructuredImageLoader(
            file_path=str(file_path),
            strategy="ocr_only",  # Force OCR processing
            mode="elements"
        )
    elif file_path.suffix.lower() == '.pdf':
        # For PDFs, use UnstructuredLoader with OCR strategy
        loader = UnstructuredLoader(
            file_path=str(file_path),
            strategy="ocr_only",  # Force OCR processing for PDFs with images
            mode="elements"
        )
    else:
        print(f"Unsupported file type: {file_path.suffix}")
        return []
    
    try:
        docs = loader.load()
        print(f"Successfully loaded {len(docs)} elements from {file_path.name}")
        return docs
    except Exception as e:
        print(f"Error loading {file_path.name}: {e}")
        return []

def main():
    # Example usage with different file types
    files_to_process = [
       # "docs/IMG_8310.jpeg",
        #"docs/IMG_8311.jpeg", 
        #"docs/document.pdf",
        #"docs/Orting.pdf"
        "1/ENG.pdf"
    ]
    
    for file_path in files_to_process:
        print(f"\n{'='*50}")
        print(f"Processing: {file_path}")
        print(f"{'='*50}")
        
        docs = load_with_ocr(file_path)
        
        if docs:
            # Print first few elements
            for i, doc in enumerate(docs[:3]):  # Show first 3 elements
                print(f"\nElement {i+1}:")
                print(f"Type: {doc.metadata.get('category', 'Unknown')}")
                print(f"Content: {doc.page_content[:200]}...")
                if len(doc.page_content) > 200:
                    print(f"Total length: {len(doc.page_content)} characters")
        
        print(f"\nTotal elements extracted: {len(docs)}")

if __name__ == "__main__":
    main()
