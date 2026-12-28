import PyPDF2
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')

from nltk.tokenize import word_tokenize

files=[
    r"C:\Users\Krishna\Downloads\HR_Policy_Document.pdf",
    r"C:\Users\Krishna\Downloads\Employee_Conduct_Policy.pdf",
    r"C:\Users\Krishna\Downloads\Workplace_Safety_Policy.pdf",
    r"C:\Users\Krishna\Downloads\IT_Security_Policy.pdf",
    r"C:\Users\Krishna\Downloads\Employee_Attendance_Policy.pdf"
]

documents=[]

for file in files:
    reader=PyPDF2.PdfReader(file)
    text=""
    for page in reader.pages:
        text+=page.extract_text()
    documents.append(text)
  
print("Documents Loaded:",len(documents))



query=input("Ask Question: ")

query_tokens=word_tokenize(query)

print("Query Tokens:",query_tokens)

for doc in documents:

    tokens=word_tokenize(doc)
    # print(f"""
    #       **************************
    #       Document Tokens: {tokens}
    #       **************************
    #       """)

    common=set(tokens).intersection(set(query_tokens))

    print("Common Tokens:",common)

    if len(common)>0:
        print("\nRelevant Section:\n")
        print(doc[:500])