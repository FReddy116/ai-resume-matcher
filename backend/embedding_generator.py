# from sentence_transformers import SentenceTransformer

# model = SentenceTransformer("all-MiniLM-L6-v2")

# def generate_embedding(text):
#     """
#     Convert text into vector embedding
#     """

#     embedding = model.encode(text)

#     return embedding
from sentence_transformers import SentenceTransformer

# load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embedding(text):

    embedding = model.encode(text)

    return embedding


# TEST CODE
if __name__ == "__main__":

    test_text = "Python AWS Docker Kubernetes"

    vector = generate_embedding(test_text)

    print("Embedding Vector Length:", len(vector))
    print("First 10 values:", vector[:10])