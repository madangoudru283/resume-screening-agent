import os
import glob
import logging
import pandas as pd
from dotenv import load_dotenv

from utils.parser import extract_text_from_pdf
from utils.extractor import clean_text, extract_contact_info, extract_skills, extract_education, extract_experience_summary
from utils.scorer import calculate_hybrid_scores, generate_reasons

# Set up logging configuration to capture execution logs to both file and console
def setup_logging():
    log_format = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    # Overwrite old logs on new runs
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        handlers=[
            logging.FileHandler("screening.log", mode="w", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

def main():
    setup_logging()
    logger = logging.getLogger("ScreeningAgent")
    
    # Load configurations
    load_dotenv()
    resumes_dir = os.getenv("RESUMES_DIR", "resumes")
    jd_path = os.getenv("JD_PATH", "job_description/jd.txt")
    output_dir = os.getenv("OUTPUT_DIR", "output")
    
    # Ensure required folders exist
    os.makedirs(resumes_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)
    
    logger.info("=" * 65)
    logger.info("           RESUME SCREENING AGENT - INITIALIZING RUN           ")
    logger.info("=" * 65)
    
    # 1. Load and Parse Job Description (JD)
    if not os.path.exists(jd_path):
        logger.error(f"Job description file not found at: {jd_path}")
        logger.error("Please create the file or check the path configurations.")
        return
        
    with open(jd_path, "r", encoding="utf-8") as f:
        jd_text = f.read()
        
    if not jd_text.strip():
        logger.error("Job description file is empty.")
        return
        
    logger.info(f"Successfully loaded job description from: '{jd_path}'")
    
    # Clean JD text and extract required skills
    cleaned_jd = clean_text(jd_text)
    jd_skills = extract_skills(jd_text)
    logger.info(f"Extracted {len(jd_skills)} target skills from Job Description: {', '.join(sorted(list(jd_skills)))}")
    
    # 2. Retrieve PDF Resumes
    pdf_files = glob.glob(os.path.join(resumes_dir, "*.pdf"))
    if not pdf_files:
        logger.warning(f"No PDF resumes found in directory: '{resumes_dir}/'")
        logger.info("Please add PDF resumes or execute: python generate_test_data.py")
        return
        
    logger.info(f"Found {len(pdf_files)} PDF resume(s) for evaluation.")
    logger.info("-" * 65)
    
    # 3. Parse Resumes and Extract Candidate Information
    candidates = []
    resume_texts = []
    resume_skills_list = []
    
    for pdf_path in pdf_files:
        filename = os.path.basename(pdf_path)
        logger.info(f"Analyzing candidate profile: {filename}")
        try:
            # Parse PDF text
            raw_text = extract_text_from_pdf(pdf_path)
            if not raw_text.strip():
                logger.warning(f"Resume {filename} was parsed but no text content was found.")
                continue
                
            cleaned_text = clean_text(raw_text)
            
            # Extract resume features
            contact = extract_contact_info(raw_text, filename)
            skills = extract_skills(raw_text)
            education = extract_education(raw_text)
            experience = extract_experience_summary(raw_text)
            
            candidates.append({
                "Filename": filename,
                "Candidate Name": contact["name"],
                "Email": contact["email"],
                "Phone": contact["phone"],
                "Education": education,
                "Experience Summary": experience,
                "Skills": skills,
                "Raw Text": cleaned_text
            })
            resume_texts.append(cleaned_text)
            resume_skills_list.append(skills)
            logger.info(f"  |- Candidate Name: {contact['name']} | Email: {contact['email']}")
            logger.info(f"  |- Skills Identified: {len(skills)} found")
            
        except Exception as e:
            logger.error(f"Failed to process candidate {filename}: {e}", exc_info=True)
            
    if not candidates:
        logger.error("No resumes were successfully processed.")
        return
        
    # 4. Perform Scoring (TF-IDF Similarity + Skill Matching Ratio)
    logger.info("\nEvaluating matching metrics using Hybrid Scorer...")
    hybrid_scores, tfidf_scores, skills_scores = calculate_hybrid_scores(
        resume_texts, cleaned_jd, resume_skills_list, jd_skills
    )
    
    # Populate detailed metrics and generate matching explanations
    for idx, candidate in enumerate(candidates):
        h_score = hybrid_scores[idx]
        t_score = tfidf_scores[idx]
        s_score = skills_scores[idx]
        
        candidate["Match Score (%)"] = round(h_score * 100, 2)
        candidate["TF-IDF Similarity (%)"] = round(t_score * 100, 2)
        candidate["Skills Score (%)"] = round(s_score * 100, 2)
        
        # Intersections
        matched_set = candidate["Skills"].intersection(jd_skills)
        unmatched_set = jd_skills.difference(candidate["Skills"])
        
        candidate["Matched Skills"] = ", ".join(sorted(list(matched_set)))
        candidate["Unmatched Skills"] = ", ".join(sorted(list(unmatched_set)))
        
        # Generate match explanations
        reasons = generate_reasons(
            candidate["Candidate Name"],
            candidate["Skills"],
            jd_skills,
            candidate["Education"],
            candidate["Experience Summary"],
            t_score,
            s_score
        )
        candidate["Top 3 Reasons"] = "; ".join(reasons)
        candidate["Reasons List"] = reasons
        
        # Cleanup temporary keys
        del candidate["Raw Text"]
        candidate["Extracted Skills"] = ", ".join(sorted(list(candidate["Skills"])))
        del candidate["Skills"]
        
    # 5. Compile Rankings and Sort Candidates
    df = pd.DataFrame(candidates)
    df = df.sort_values(by="Match Score (%)", ascending=False).reset_index(drop=True)
    df.index = df.index + 1  # Make Rank 1-indexed
    df.index.name = "Rank"
    
    # 6. Save Reports (CSV and JSON)
    csv_path = os.path.join(output_dir, "ranking.csv")
    json_path = os.path.join(output_dir, "ranking.json")
    
    # Select subset of clean columns for CSV
    csv_columns = [
        "Filename", "Candidate Name", "Email", "Phone", 
        "Match Score (%)", "TF-IDF Similarity (%)", "Skills Score (%)", 
        "Education", "Matched Skills", "Top 3 Reasons"
    ]
    df[csv_columns].to_csv(csv_path)
    
    # Save complete structured data to JSON
    df.reset_index().to_json(json_path, orient="records", indent=4)
    
    logger.info("-" * 65)
    logger.info("Screening process complete! Outputs exported:")
    logger.info(f"  - CSV: {csv_path}")
    logger.info(f"  - JSON: {json_path}")
    logger.info("=" * 65)
    
    # 7. Print Beautiful Console Report Table & Cards
    print("\n" + "=" * 90)
    print(" " * 28 + "ATS SCREENING RESULTS DASHBOARD")
    print("=" * 90)
    
    for rank, row in df.iterrows():
        print(f"\n[RANK #{rank}]  * {row['Candidate Name'].upper()} *")
        print(f"  |- Email: {row['Email']}  |  Phone: {row['Phone']}")
        print(f"  |- Filename: {row['Filename']}")
        print(f"  |- Education: {row['Education']}")
        
        score_val = row['Match Score (%)']
        status = "WEAK MATCH"
        if score_val >= 75:
            status = "STRONG MATCH"
        elif score_val >= 40:
            status = "MODERATE MATCH"
            
        print(f"  |- MATCH SCORE: {score_val}%  ({status})")
        print(f"  |  [TF-IDF Sim: {row['TF-IDF Similarity (%)']}%  |  Skills Match: {row['Skills Score (%)']}%]")
        print(f"  |- Matched Skills: {row['Matched Skills'] if row['Matched Skills'] else 'None'}")
        if row['Unmatched Skills']:
            print(f"  |- Missing Skills: {row['Unmatched Skills']}")
            
        print("  |- Top 3 Matching Reasons:")
        for r_idx, reason in enumerate(row['Reasons List']):
            print(f"     {r_idx + 1}. {reason}")
        print("-" * 90)
    print("=" * 90)

if __name__ == "__main__":
    main()
