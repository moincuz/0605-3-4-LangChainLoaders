from langchain_community.document_loaders import PyPDFLoader
from pathlib import Path

#pdf_path = Path("docs/Trade-inInstructions.pdf")
#pdf_path = Path("docs/document.pdf")
pdf_path = Path("1/ENG.pdf")
loader    = PyPDFLoader(file_path=str(pdf_path))

docs = loader.load()        # one Document **per page**

print(len(docs), docs[0].metadata)
print(docs[0].page_content)

