# from langchain_text_splitters import CharacterTextSplitter

# text = """Avengers: Doomsday is a 2026 American superhero film based on Marvel Comics featuring the superhero team the Avengers. Produced by Marvel Studios and AGBO, and distributed by Walt Disney Studios Motion Pictures, it is the sequel to Avengers: Endgame (2019) and the 39th film in the Marvel Cinematic Universe (MCU). Directed by Anthony and Joe Russo, and written by Stephen McFeely and Michael Waldron, the film features an ensemble cast led by Robert Downey Jr. as Victor von Doom / Doctor Doom. In the film, after Doom triggers the collapse of the multiverse, members of the Avengers, Fantastic Four, and X-Men unite in an attempt to save their three respective universes.
# """

# splitter = CharacterTextSplitter(
#     chunk_size=100,
#     chunk_overlap=0,
#     separator=''
# )

# result = splitter.split_text(text)

# print(result)




# from document 

from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("7_Langchain_Document_Loader\dl-curriculum.pdf")

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''
)

result = splitter.split_documents(docs)

print(result[1].page_content)