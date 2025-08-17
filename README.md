# LangChain Loaders Exercise

This project demonstrates various document loading techniques using LangChain, including OCR (Optical Character Recognition) for extracting text from images and PDFs.

## 🚀 Features

- **PDF Loading**: Extract text from PDF documents using different strategies
- **OCR Processing**: Extract text from images (JPEG, PNG, TIFF, BMP) using OCR
- **CSV Loading**: Load and process CSV files
- **REST API Integration**: Load data from REST APIs
- **Multiple Loader Types**: PyPDF, Unstructured, and custom loaders

## 📁 Project Structure

```
LoadersExercise/
├── docs/                          # Document files for testing
│   ├── document.pdf
│   ├── IMG_8310.jpeg
│   ├── IMG_8311.jpeg
│   ├── Orting.pdf
│   └── Trade-InInstructions.pdf
├── OcrLoader.py                   # Main OCR loader implementation
├── loaders.py                     # Basic PDF loading examples
├── CsvLoader.py                   # CSV file loading
├── RestAPILoader.py              # REST API data loading
├── requirements.txt               # Python dependencies
├── notesForThisExercise.txt      # Setup and usage notes
└── README.md                      # This file
```

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd LoadersExercise
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   # or
   .venv\Scripts\activate     # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Install system dependencies (macOS):**
   ```bash
   brew install poppler
   brew install tesseract
   ```

## 📚 Usage Examples

### OCR Loading (Images and PDFs)
```bash
python OcrLoader.py
```

### Basic PDF Loading
```bash
python loaders.py
```

### CSV Loading
```bash
python CsvLoader.py
```

### REST API Loading
```bash
python RestAPILoader.py
```

## 🔧 Dependencies

- **LangChain**: Core framework for document processing
- **Unstructured**: Advanced document parsing with OCR support
- **PyPDF**: PDF text extraction
- **Pillow**: Image processing
- **Tesseract**: OCR engine for text extraction from images

## 📝 Notes

- The `unstructured[pdf,detect,tesseract]` package provides comprehensive OCR capabilities
- OCR processing works automatically when needed for images and image-heavy PDFs
- Different loader types are optimized for different document formats

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This project is for educational purposes and learning LangChain document loading techniques.
