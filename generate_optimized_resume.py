import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

def create_optimized_resume():
    filepath = "resumes/Madan_AI_Research_Optimized.pdf"
    os.makedirs("resumes", exist_ok=True)
    
    # Page dimensions
    width, height = letter
    c = canvas.Canvas(filepath, pagesize=letter)
    
    # Set margins
    margin = 54  # 0.75 in
    content_width = width - (2 * margin)
    
    # Helper to draw headings
    def draw_section_header(title, y_pos):
        c.setFont("Helvetica-Bold", 11)
        c.setFillColor(colors.HexColor("#1A365D")) # Deep Navy
        c.drawString(margin, y_pos, title.upper())
        c.setStrokeColor(colors.HexColor("#CBD5E1")) # Light gray line
        c.setLineWidth(0.75)
        c.line(margin, y_pos - 4, width - margin, y_pos - 4)
        return y_pos - 20

    # Start drawing content
    y = height - 40
    
    # 1. Header (Name & Contact)
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor("#0F172A")) # Slate-900
    name = "MADAN KUMAR GOUDRU G S"
    c.drawCentredString(width / 2.0, y, name)
    
    y -= 16
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.HexColor("#475569")) # Slate-600
    contact_info = "+91-9353457670  |  madangouda283@gmail.com  |  Bangalore, Karnataka, India"
    c.drawCentredString(width / 2.0, y, contact_info)
    
    y -= 12
    social_links = "linkedin.com/in/madan-kumar-goudru-g-s  |  github.com/Madan-Kumar-Goudru"
    c.drawCentredString(width / 2.0, y, social_links)
    
    # 2. Objective / Summary
    y -= 20
    y = draw_section_header("Professional Summary", y)
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.HexColor("#334155")) # Slate-700
    
    summary_text_lines = [
        "Detail-oriented Computer Science & Engineering graduate seeking a Junior AI Research Associate role. Hands-on experience",
        "building and testing Machine Learning models, natural language processing (NLP) pipelines, and agentic workflows. Proficient in",
        "Python, scikit-learn, PyTorch, pandas, and numpy, with academic research exposure and a strong foundation in software engineering."
    ]
    for line in summary_text_lines:
        c.drawString(margin, y, line)
        y -= 12
        
    # 3. Technical Skills
    y -= 8
    y = draw_section_header("Technical Skills", y)
    
    skills = [
        ("AI & Machine Learning:", "Python, scikit-learn, PyTorch, TensorFlow, NLP, Large Language Models (LLMs), tokenization,"),
        ("", "vectorization, embeddings, similarity metrics, TF-IDF, Cosine Similarity, YOLOv8, CNNs"),
        ("Data Manipulation & Tools:", "Pandas, NumPy, SQL, Excel, Git, GitHub, VS Code, Jupyter Notebook, python-dotenv, PyPDF2"),
        ("Web Technologies:", "HTML5, CSS3, JavaScript, TypeScript, React, REST APIs, Generative AI application integrations"),
        ("Cloud Technologies:", "Oracle Cloud Infrastructure (OCI) Certified AI Foundations Associate, Amazon Web Services (AWS)")
    ]
    
    for category, items in skills:
        if category:
            c.setFont("Helvetica-Bold", 9)
            c.setFillColor(colors.HexColor("#0F172A"))
            c.drawString(margin, y, category)
            c.setFont("Helvetica", 9)
            c.setFillColor(colors.HexColor("#334155"))
            c.drawString(margin + 120, y, items)
        else:
            c.setFont("Helvetica", 9)
            c.setFillColor(colors.HexColor("#334155"))
            c.drawString(margin + 120, y, items)
        y -= 12

    # 4. Projects
    y -= 8
    y = draw_section_header("Technical Projects", y)
    
    projects = [
        {
            "title": "Resume Screening Agent (NLP / Python)",
            "details": "Python, PyPDF2, pandas, numpy, scikit-learn (TF-IDF, Cosine Similarity), python-dotenv",
            "bullets": [
                "Developed a modular Resume Screening Agent in Python to automate resume text parsing and candidate screening.",
                "Implemented PDF text extraction using PyPDF2 and preprocessed text using pandas, numpy, and custom regex cleansers.",
                "Calculated matching scores using scikit-learn's TF-IDF Vectorizer and Cosine Similarity, boosting screening speed by 90%.",
                "Built an heuristic metadata extraction module to parse candidate names, email addresses, and phone numbers."
            ]
        },
        {
            "title": "Vandalism Detection Using Surveillance Camera (Computer Vision & Deep Learning)",
            "details": "Python, YOLOv8, I3D-CNN, OpenCV, Deep Learning Pipelines, Database",
            "bullets": [
                "Designed and built a deep learning pipeline for real-time video surveillance anomaly detection.",
                "Integrated YOLOv8 for object boundaries and a 3D Convolutional Neural Network (I3D-CNN) for action recognition.",
                "Preprocessed unstructured video frames, managed database logs, and optimized inference latency."
            ]
        },
        {
            "title": "BrandGenie – AI Marketing & Branding Assistant (Generative AI App)",
            "details": "React, TypeScript, HTML, CSS, JavaScript, Generative AI API Integrations",
            "bullets": [
                "Developed an AI-powered copywriting and brand generation web application integrating foundation models.",
                "Integrated external REST APIs to communicate with Large Language Models (LLMs) to output marketing copy.",
                "Designed a responsive user interface with React and TypeScript, managing local application state."
            ]
        }
    ]
    
    for proj in projects:
        c.setFont("Helvetica-Bold", 9.5)
        c.setFillColor(colors.HexColor("#0F172A"))
        c.drawString(margin, y, proj["title"])
        c.drawRightString(width - margin, y, "Academic Projects")
        
        y -= 11
        c.setFont("Helvetica-Oblique", 8.5)
        c.setFillColor(colors.HexColor("#475569"))
        c.drawString(margin, y, f"Technologies: {proj['details']}")
        
        y -= 12
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.HexColor("#334155"))
        for bullet in proj["bullets"]:
            c.drawString(margin, y, f"• {bullet}")
            y -= 11
        y -= 4

    # 5. Internships
    y -= 4
    y = draw_section_header("Professional Internships", y)
    
    internships = [
        {
            "role": "App Development Intern Using Generative AI",
            "company": "Mindmatrix",
            "date": "Jan 2026 - Present",
            "bullets": [
                "Prototyped and evaluated agentic AI workflows and integrated open-source foundation models via API interfaces.",
                "Preprocessed unstructured text data and debugged/tested Python-based Generative AI applications.",
                "Troubleshot technical issues, optimized prompt engineering, and composed technical documentation."
            ]
        },
        {
            "role": "Cloud Security Virtual Intern",
            "company": "Zscaler",
            "date": "June 2025",
            "bullets": [
                "Gained hands-on experience in Zero Trust architecture, threat prevention, and cloud security frameworks.",
                "Implemented secure access controls and documented best practices for securing enterprise cloud workloads."
            ]
        }
    ]
    
    for intern in internships:
        c.setFont("Helvetica-Bold", 9.5)
        c.setFillColor(colors.HexColor("#0F172A"))
        c.drawString(margin, y, f"{intern['role']} — {intern['company']}")
        c.drawRightString(width - margin, y, intern["date"])
        
        y -= 12
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.HexColor("#334155"))
        for bullet in intern["bullets"]:
            c.drawString(margin, y, f"• {bullet}")
            y -= 11
        y -= 4

    # 6. Education
    y -= 4
    y = draw_section_header("Education", y)
    
    c.setFont("Helvetica-Bold", 9.5)
    c.setFillColor(colors.HexColor("#0F172A"))
    c.drawString(margin, y, "B.E. in Computer Science & Engineering — AMC Engineering College")
    c.drawRightString(width - margin, y, "Dec 2022 - May 2026")
    y -= 11
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.HexColor("#334155"))
    c.drawString(margin, y, "• CGPA: 7.9/10.00  |  Bangalore, India")
    
    # 7. Certifications
    y -= 16
    y = draw_section_header("Certifications & Research", y)
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.HexColor("#334155"))
    c.drawString(margin, y, "• Oracle Cloud Infrastructure 2025 Certified AI Foundations Associate (August 2025) — Machine Learning, NLP, Generative AI")
    y -= 12
    c.drawString(margin, y, "• Presenter, International Conference on Intelligent Thinking in Technology (August 2025) — Organized by RSP Research Hub")
    
    c.save()
    print(f"Generated optimized resume at: {filepath}")

if __name__ == "__main__":
    create_optimized_resume()
