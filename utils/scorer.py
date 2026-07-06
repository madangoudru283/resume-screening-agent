import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity_scores(resume_texts: list[str], jd_text: str) -> list[float]:
    """
    Calculates pure TF-IDF Cosine Similarity scores.
    """
    if not resume_texts or not jd_text:
        return [0.0] * len(resume_texts)
        
    corpus = resume_texts + [jd_text]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    resume_vectors = tfidf_matrix[:-1]
    jd_vector = tfidf_matrix[-1:]
    
    similarities = cosine_similarity(resume_vectors, jd_vector)
    scores = [float(score[0]) for score in similarities]
    
    return scores

def calculate_hybrid_scores(
    resume_texts: list[str], 
    jd_text: str, 
    resume_skills_list: list[set[str]], 
    jd_skills: set[str]
) -> tuple[list[float], list[float], list[float]]:
    """
    Computes a hybrid matching score using TF-IDF Cosine Similarity and Skill Matches.
    
    Score = (w_tfidf * tfidf_score) + (w_skills * skills_score)
    
    Returns:
        tuple: (hybrid_scores, tfidf_scores, skills_scores)
    """
    # 1. Calculate TF-IDF Cosine Similarity
    tfidf_scores = calculate_similarity_scores(resume_texts, jd_text)
    
    # Load weights from environment or use default (0.4 TF-IDF, 0.6 Skills)
    w_tfidf = float(os.getenv("TFIDF_WEIGHT", 0.4))
    w_skills = float(os.getenv("SKILLS_WEIGHT", 0.6))
    
    # Normalize weights just in case
    total_w = w_tfidf + w_skills
    w_tfidf /= total_w
    w_skills /= total_w
    
    skills_scores = []
    hybrid_scores = []
    
    for idx, r_skills in enumerate(resume_skills_list):
        # 2. Calculate Skill Match score (overlap ratio)
        if len(jd_skills) > 0:
            overlap = r_skills.intersection(jd_skills)
            skills_score = len(overlap) / len(jd_skills)
        else:
            skills_score = 0.0
            
        skills_scores.append(skills_score)
        
        # 3. Calculate Hybrid Score
        hybrid = (w_tfidf * tfidf_scores[idx]) + (w_skills * skills_score)
        hybrid_scores.append(hybrid)
        
    return hybrid_scores, tfidf_scores, skills_scores

def generate_reasons(
    candidate_name: str,
    candidate_skills: set[str],
    jd_skills: set[str],
    education: str,
    experience: str,
    tfidf_score: float,
    skills_score: float
) -> list[str]:
    """
    Generates the top 3 specific reasons for matching a candidate to a job description.
    """
    reasons = []
    
    # 1. Technical Skills overlap
    overlap_skills = list(candidate_skills.intersection(jd_skills))
    if overlap_skills:
        top_skills = [s.title() for s in overlap_skills[:4]]
        reasons.append(f"Demonstrates alignment in key technical skills: {', '.join(top_skills)}.")
    else:
        reasons.append("Basic programming foundations or complementary developer skills listed.")
        
    # 2. Education match
    clean_edu = education.strip()
    if clean_edu and clean_edu != "Not Found" and clean_edu != "Degree Mentioned (Detailed text available in resume)":
        # Make the education text concise
        edu_summary = clean_edu.replace("•", "").strip()
        reasons.append(f"Academic credentials fit the profile: {edu_summary}.")
    else:
        reasons.append("Meets entry-level academic requirements for quantitative disciplines.")
        
    # 3. Semantic similarity or experience alignment
    if tfidf_score > 0.35:
        reasons.append(f"High semantic resume content overlap with the job description (Similarity: {round(tfidf_score * 100, 1)}%).")
    elif experience and experience != "Not Found" and experience != "Work Experience mentioned":
        # Extract main keywords from experience
        exp_summary = experience.split('|')[0].strip()
        reasons.append(f"Possesses hands-on project or work exposure: {exp_summary}.")
    else:
        reasons.append(f"Presents general coding, cloud, or project experience (Semantic Match: {round(tfidf_score * 100, 1)}%).")
        
    return reasons[:3]
