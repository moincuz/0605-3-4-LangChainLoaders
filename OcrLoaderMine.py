
from langchain_community.document_loaders import UnstructuredPDFLoader

loader = UnstructuredPDFLoader(
    file_path       = "docs/Scanned_IMG_8310.jpeg",
    #file_path       = "docs/document.pdf",
   # file_path       = "docs/Orting.pdf",
    strategy        = "auto",   # detects mixed text + images page-by-page
    mode            = "elements"  # keeps headers, tables, paragraphs separate
)
docs = loader.load()

#print(docs[0].page_content)
print(len(docs), docs[0].metadata)