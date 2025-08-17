
from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(
    file_path      = "docs/HotelIssue.csv",
    csv_args       = {"delimiter": ","},     # anything you’d pass to Python’s csv.DictReader
    encoding       = "utf-8"
  #  metadata_fields = ["Case Number","Case Name","eFiling Title"]  # copy these columns into metadata
)

docs = loader.load()

for i,doc in enumerate(docs):
   # print(i,doc.metadata)
    print(f"--- Mansur Document {i+1} ---")
    print(doc.page_content)
    print()