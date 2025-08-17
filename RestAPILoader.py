import requests
from langchain_core.documents import Document
from langchain_community.document_loaders import JSONLoader

url = "https://api.github.com/repos/langchain-ai/langchain/issues?state=open"
response = requests.get(url, timeout=15)
response.raise_for_status()

loader = JSONLoader(
    file_path="github_issues.json",  # We need to save to a file since JSONLoader expects a file
    jq_schema=".[]",                 # Process each item in the array
    content_key="body",              # Extract the 'body' field as content
    metadata_func=lambda record, metadata: {**metadata, **{k: record.get(k) for k in ["html_url", "title", "state", "user"]}}
)

# First save the response to a file, looks like this is a new style
with open("github_issues.json", "w") as f:
    f.write(response.text)

docs = loader.load()

for i, doc in enumerate(docs):
    print(f"Document {i+1}:")
    print(doc.page_content)
    print("\nMetadata:")
    print(doc.metadata)
    print("\n")