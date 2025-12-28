from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match(resume_text, job_text):
    vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    max_df=0.9,
    min_df=1,
    sublinear_tf=True,
    stop_words='english'
)


    vectors = vectorizer.fit_transform([resume_text, job_text])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])

    return round(similarity[0][0] * 100, 2)

def find_missing_skills(resume_text, job_text, skills):
    missing = []
    for skill_group in skills:
        variants = skill_group.split("|")
        if any(v in job_text for v in variants) and not any(v in resume_text for v in variants):
            missing.append(variants[0])
    return missing


def weighted_skill_score(resume_text, job_text, skills):
    score = 0
    max_score = 0

    for skill_group, weight in skills.items():
        variants = skill_group.split("|")

        if any(v in job_text for v in variants):
            max_score += weight
            if any(v in resume_text for v in variants):
                score += weight

    return round((score / max_score) * 100, 2) if max_score else 0


