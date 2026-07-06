import re
import os
import string

# Predefined dictionary of technical and soft skills relevant to AI/ML and Data Analytics roles
SKILLS_DICT = {
    # Programming Languages
    "python", "java", "scala", "julia", "sql", "html", "css", "javascript", "typescript",
    # ML/DL Frameworks
    "scikit-learn", "sklearn", "pytorch", "tensorflow", "keras", "xgboost", "lightgbm",
    # Data Manipulation & Stats
    "pandas", "numpy", "scipy", "statsmodels", "matplotlib", "seaborn", "r", "statistics",
    # NLP & Gen AI
    "nlp", "natural language processing", "llm", "large language models", "transformers",
    "bert", "gpt", "tokenization", "embeddings", "vectorization", "similarity metrics",
    "agentic", "langchain", "llamaindex", "huggingface", "generative ai", "gen ai",
    # Computer Vision
    "computer vision", "opencv", "yolo", "yolov8", "cnn", "image processing",
    # Databases & Big Data
    "mysql", "postgresql", "oracle", "mongodb", "spark", "hadoop", "hive", "etl", "data warehousing",
    # Business Intelligence
    "excel", "tableau", "power bi", "powerbi", "qlik", "looker",
    # MLOps & Cloud
    "git", "github", "docker", "kubernetes", "aws", "oci", "gcp", "azure", "mlflow", "airflow",
    # Other / Software Engineering
    "django", "flask", "fastapi", "rest api", "api integration", "software development", "linux", "bash"
}

def clean_text(text: str) -> str:
    """
    Cleans raw text for TF-IDF vectorization and scoring.
    """
    if not text:
        return ""
    
    # Convert to lowercase
    cleaned = text.lower()
    
    # Replace newlines, tabs, and carriage returns with a space
    cleaned = re.sub(r'[\r\n\t]+', ' ', cleaned)
    
    # Remove punctuation (retaining spaces and letters)
    cleaned = cleaned.translate(str.maketrans('', '', string.punctuation))
    
    # Remove extra whitespace
    cleaned = re.sub(r'\s+', ' ', cleaned)
    
    return cleaned.strip()

def extract_contact_info(text: str, filename: str = "") -> dict:
    """
    Extracts Candidate Name, Email, and Phone number using regex and heuristics.
    """
    info = {
        "name": "Unknown",
        "email": "Not Found",
        "phone": "Not Found"
    }
    
    if not text:
        return info
        
    # 1. Extract Email Address
    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    emails = re.findall(email_pattern, text)
    if emails:
        info["email"] = emails[0].strip()
        
    # 2. Extract Phone Number
    # Pattern designed to capture standard Indian/US formats: +91-9353457670, +1 (555) 555-5555, 9353457670, etc.
    phone_pattern = r'\+?\d{1,4}[-.\s]?\d{10}|\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3,4}[-.\s]?\d{4}|\b\d{10}\b'
    phones = re.findall(phone_pattern, text)
    if phones:
        info["phone"] = phones[0].strip()
        
    # 3. Extract Name Heuristics
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    if lines:
        for line in lines[:5]:
            words = line.split()
            # A candidate name is usually 2 to 5 alphabetical words
            if 2 <= len(words) <= 5 and all(w.isalpha() for w in words):
                # Ensure it's not a common header/label
                if not any(kw in line.lower() for kw in [
                    "resume", "cv", "curriculum", "vitae", "page", "contact", 
                    "summary", "objective", "education", "experience", "skills", 
                    "projects", "certifications", "profile", "about"
                ]):
                    info["name"] = line
                    break
                    
    # Fallback to filename (without extension) if name remains Unknown
    if info["name"] == "Unknown" and filename:
        name_from_file = os.path.splitext(filename)[0]
        # Replace hyphens/underscores and capitalize words
        name_from_file = re.sub(r'[-_]', ' ', name_from_file).title()
        info["name"] = name_from_file
        
    return info

def extract_skills(text: str) -> set[str]:
    """
    Extracts all technical skills matching the predefined dictionary from the text.
    Uses regex boundary matching to prevent partial word hits (e.g., 'R' matching in 'Research').
    """
    if not text:
        return set()
        
    extracted = set()
    text_lower = text.lower()
    
    for skill in SKILLS_DICT:
        # Construct pattern with word boundaries. Handle special characters in skills like C++ or Power BI.
        escaped_skill = re.escape(skill)
        # Special boundary checks for keywords like .net, c++, power bi, etc.
        if skill in ["power bi", "powerbi", "gen ai", "generative ai", "rest api", "api integration", "data warehousing", "data visualization"]:
            pattern = rf'\b{escaped_skill}\b'
        elif skill == "r":
            # For 'R', ensure it stands alone as a word and is not just any single character
            pattern = r'\b[rR]\b'
        else:
            pattern = rf'\b{escaped_skill}\b'
            
        if re.search(pattern, text_lower):
            extracted.add(skill)
            
    return extracted

def extract_education(text: str) -> str:
    """
    Extracts the highest education degree or line from the text.
    """
    if not text:
        return "Not Found"
        
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    
    # Heuristic 1: Find "EDUCATION" header and check the lines immediately following it
    edu_header_idx = -1
    for idx, line in enumerate(lines):
        if line.lower() in ["education", "academic qualification", "academic background", "education details"]:
            edu_header_idx = idx
            break
            
    if edu_header_idx != -1:
        # Search the next 3 lines after the education header
        for offset in range(1, 4):
            if edu_header_idx + offset < len(lines):
                candidate_line = lines[edu_header_idx + offset]
                # Avoid other section headers or short spacer lines
                if len(candidate_line) > 10 and not any(h in candidate_line.lower() for h in [
                    "experience", "projects", "skills", "certifications", "internship", "employment"
                ]):
                    return candidate_line
                    
    # Heuristic 2: Fallback to searching the entire text for degrees (BE, BS, BTech, MS, PhD)
    degree_pattern = r'\b(?:B\.?E\.?|B\.?S\.?|B\.?Tech|Bachelor|M\.?S\.?|M\.?Tech|Master|Ph\.?D|PhD)\b'
    for line in lines:
        if re.search(degree_pattern, line, re.IGNORECASE):
            if 10 < len(line) < 120:
                return line
                
    # Heuristic 3: Fallback to general study fields, ignoring action verbs (to filter out bullet points like "prompt engineering")
    field_pattern = r'\b(?:Computer Science|Data Science|Statistics|Mathematics|Engineering|Physics)\b'
    for line in lines:
        if re.search(field_pattern, line, re.IGNORECASE):
            if not any(verb in line.lower() for verb in ["developed", "built", "optimized", "managed", "designed", "implemented", "worked", "tested", "completed"]):
                if 10 < len(line) < 120:
                    return line
                    
    return "Degree Mentioned (Detailed text available in resume)"

def extract_experience_summary(text: str) -> str:
    """
    Extracts a quick summary of work experience based on keyword matching.
    """
    if not text:
        return "Not Found"
        
    exp_keywords = ["experience", "internship", "intern", "developer", "engineer", "analyst", "researcher"]
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    
    captured_details = []
    for line in lines:
        if any(kw in line.lower() for kw in exp_keywords):
            if 15 < len(line) < 120:
                captured_details.append(line)
                if len(captured_details) >= 2:
                    break
                    
    if captured_details:
        return " | ".join(captured_details)
        
    return "Work Experience mentioned"
