from chromadb.utils import embedding_functions

ef = embedding_functions.ONNXMiniLM_L6_V2()
ef(["test sentence"])
print("Model downloaded successfully")
