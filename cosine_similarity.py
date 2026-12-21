from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

docs = {
    "D1": "How do I reset my password?",
    "D2": "what are your business hours?",
    "D3": "How do I get a refund?"
}

queries = [
    ("I forgot my login information", "D1"),
    ("when are you open?", "D2"),
    ("I want to return my purchase", "D3")
]

# Embed the documents
doc_embeddings = model.encode(list(docs.values()))
def cosine_similarity(vec1, vec2):
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm_vec1 = sum(a * a for a in vec1) ** 0.5
    norm_vec2 = sum(b * b for b in vec2) ** 0.5
    return dot_product / (norm_vec1 * norm_vec2)


correct = 0
for (query_text, gold_id) in queries:
    print("query:", query_text, "gold:", gold_id)
    q = model.encode([query_text])[0]
    print("query embedding:", q)
    # score each doc id by cosine similarity(q, doc_embeddings[gold_id])
    scores = {doc_id: cosine_similarity( q, doc_embeddings[i]) for i, doc_id in enumerate(docs.keys())}
    print("scores:", scores)
    best_id = max(scores, key=scores.get)
    print("best_id:", best_id)
    if best_id == gold_id:
        correct += 1
    print(query_text, "-> predicted", best_id, "(gold:", gold_id +")")
accuracy_at_1 = correct / len(queries)
print("accuracy@1 =", accuracy_at_1)

# ==================================================================

# S1 = "How do I reset my password?"
# S2 = "I forgot my password, how can I change it?"
# S3 = "I want to order a pizza."

# # Get Embeddings for the sentences
# e1, e2, e3 = model.encode([S1, S2, S3])
# print("dim:", len(e1), len(e2), len(e3))

# # Compute cosine similarity between the embeddings (finding the angle between the vectors, which is a measure of similarity between the two sentences)
# def cosine_similarity(vec1, vec2):
#     dot_product = sum(a * b for a, b in zip(vec1[0], vec2[0]))
#     norm_vec1 = sum(a * a for a in vec1[0]) ** 0.5
#     norm_vec2 = sum(b * b for b in vec2[0]) ** 0.5
#     return dot_product / (norm_vec1 * norm_vec2)


# result1 = cosine_similarity([e1], [e2])
# print("Cosine similarity between S1 and S2:", result1)

# result2 = cosine_similarity([e1], [e3])
# print("Cosine similarity between S1 and S3:", result2)