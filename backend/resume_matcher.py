from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')


def match_resumes(job_description, resume_texts, resume_names):

    jd_embedding = model.encode(job_description)

    resume_embeddings = model.encode(resume_texts)

    similarity_scores = cosine_similarity(
        [jd_embedding],
        resume_embeddings
    )[0]

    results = []

    for i in range(len(resume_names)):
        results.append({
            "resume": resume_names[i],
            "score": float(similarity_scores[i])
        })

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return results