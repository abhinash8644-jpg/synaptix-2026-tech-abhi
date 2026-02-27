from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_score(student_skills, project_skills):
    docs = [student_skills, project_skills]
    tfidf = TfidfVectorizer().fit_transform(docs)
    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])
    return float(similarity[0][0]) * 100