import os
import subprocess
import sys

def install_and_import(package):
    try:
        __import__(package)
    except ImportError:
        print(f"Installing {package} for test data generation...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        except Exception as e:
            print(f"Failed to install package {package} automatically: {e}")
            print("Please run: pip install reportlab")
            sys.exit(1)

# Ensure reportlab is installed
install_and_import("reportlab")

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_resume_pdf(filename: str, name: str, email: str, phone: str, content_lines: list[str]):
    os.makedirs("resumes", exist_ok=True)
    filepath = os.path.join("resumes", filename)
    
    # Initialize ReportLab canvas
    c = canvas.Canvas(filepath, pagesize=letter)
    width, height = letter
    
    # Header Name
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 50, name)
    
    # Contact Info
    c.setFont("Helvetica", 9)
    c.drawString(50, height - 68, f"Email: {email} | Phone: {phone}")
    
    # Divider Line
    c.setStrokeColorRGB(0.7, 0.7, 0.7)
    c.setLineWidth(0.75)
    c.line(50, height - 76, width - 50, height - 76)
    
    # Content body
    y = height - 100
    c.setFont("Helvetica", 9.5)
    for line in content_lines:
        if line.startswith("##"):
            y -= 12
            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, y, line.replace("##", "").strip())
            y -= 12
            c.setFont("Helvetica", 9.5)
        elif line.strip() == "":
            y -= 8
        else:
            c.drawString(50, y, line.strip())
            y -= 12
            
        if y < 40:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 9.5)
            
    c.save()
    print(f"Generated test resume: {filepath}")

# Define 10 candidates with varying alignment to the Data Analyst role
candidates = [
    {
        "filename": "sarah_jenkins_senior_analyst.pdf",
        "name": "Sarah Jenkins",
        "email": "sarah.jenkins@example.com",
        "phone": "+1-555-555-0199",
        "content": [
            "## Professional Summary",
            "Senior Data Analyst with 5+ years of experience extracting insights from complex business datasets.",
            "Specialized in writing advanced SQL queries, building interactive Tableau/Power BI dashboards,",
            "and setting up robust ETL pipelines. Strong background in statistical analysis and A/B testing.",
            "",
            "## Technical Skills",
            "Programming Languages: Python, SQL, R",
            "Libraries: Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn",
            "BI & Visualization Tools: Tableau, Power BI, Excel (Pivot Tables, Power Query)",
            "Databases & ETL: PostgreSQL, MySQL, Snowflake, dbt (data build tool), ETL workflows",
            "Concepts: A/B Testing, Hypothesis testing, regression, data warehousing",
            "",
            "## Work Experience",
            "Lead Data Analyst at RetailCorp (2022 - Present)",
            "- Maintained central Tableau dashboards, reducing ad-hoc reporting requests by 40%.",
            "- Wrote complex SQL queries to model transaction data from snowflake warehouses.",
            "- Conducted A/B testing on pricing models, resulting in an 8% lift in average order value.",
            "Data Analyst at Analytics Solutions (2020 - 2022)",
            "- Built SQL queries to clean and preprocess raw user behavior logs.",
            "- Developed Power BI reports tracking user retention and acquisition funnels.",
            "",
            "## Education",
            "B.S. in Statistics - University of Michigan"
        ]
    },
    {
        "filename": "david_chen_data_analyst.pdf",
        "name": "David Chen",
        "email": "david.chen@example.com",
        "phone": "+1-555-555-0144",
        "content": [
            "## Professional Summary",
            "Data Analyst with 3 years of experience in data wrangling, cleaning, and visualization.",
            "Proficient in Python, SQL, Excel, and Tableau. Experienced in translating raw data into business intelligence.",
            "",
            "## Technical Skills",
            "Programming: Python, SQL",
            "Libraries: Pandas, NumPy, Seaborn, Matplotlib",
            "Tools: Excel (VLOOKUP, Pivot Tables), Tableau, Git, Jupyter Notebooks",
            "Analytical: Regression analysis, statistical hypothesis testing, data cleaning, data profiling",
            "",
            "## Work Experience",
            "Data Analyst at FinTech Inc (2023 - Present)",
            "- Preprocessed customer transaction datasets containing millions of rows using Python Pandas.",
            "- Created weekly Tableau dashboards monitoring key financial indicators for executive leadership.",
            "- Optimized slow SQL queries to pull data from PostgreSQL, reducing query runtime by 50%.",
            "",
            "## Education",
            "B.S. in Applied Mathematics - University of California, Berkeley"
        ]
    },
    {
        "filename": "emily_rodriguez_bi_developer.pdf",
        "name": "Emily Rodriguez",
        "email": "emily.r@example.com",
        "phone": "+1-555-555-0188",
        "content": [
            "## Professional Summary",
            "Business Intelligence Developer with 3 years of experience designing enterprise data warehouses,",
            "orchestrating ETL pipelines, and creating interactive Power BI dashboards for operational monitoring.",
            "",
            "## Technical Skills",
            "Databases: SQL Server, PostgreSQL, Snowflake",
            "BI Tools: Power BI, SSIS (Integration Services), Excel (Power Pivot)",
            "Languages: SQL, basic Python",
            "Concepts: Dimensional Modeling, ETL, Data Warehousing, star schemas, dashboards",
            "",
            "## Work Experience",
            "BI Developer at LogisticsGlobal (2023 - Present)",
            "- Architected dimensional database models and created ETL pipelines to import shipment logs.",
            "- Designed operational Power BI dashboards tracking fleet routes and dispatch efficiency.",
            "- Managed SQL servers and wrote stored procedures to automate weekly reporting runs.",
            "",
            "## Education",
            "B.S. in Information Systems - Texas A&M University"
        ]
    },
    {
        "filename": "michael_johnson_python_dev.pdf",
        "name": "Michael Johnson",
        "email": "michael.j@example.com",
        "phone": "+1-555-555-0155",
        "content": [
            "## Professional Summary",
            "Python Software Developer with 2 years of experience building web applications and REST APIs.",
            "Strong software engineering foundation, expert in backend frameworks. Basic familiarity with data cleaning.",
            "",
            "## Technical Skills",
            "Programming Languages: Python, JavaScript, HTML, CSS",
            "Frameworks: Django, Flask, FastAPI, React",
            "Database Systems: PostgreSQL, MongoDB, Redis",
            "Developer Tools: Git, GitHub, Docker, AWS (S3, EC2)",
            "",
            "## Experience",
            "Software Developer at TechInnovate (2024 - Present)",
            "- Designed and integrated REST APIs using Flask and FastAPI to communicate with mobile apps.",
            "- Collaborated on responsive front-ends using React and modern CSS frameworks.",
            "- Implemented Git version control pipelines and containerized applications with Docker.",
            "",
            "## Education",
            "B.S. in Computer Science - University of Washington"
        ]
    },
    {
        "filename": "jessica_taylor_dba.pdf",
        "name": "Jessica Taylor",
        "email": "jessica.t@example.com",
        "phone": "+1-555-555-0122",
        "content": [
            "## Professional Summary",
            "Database Administrator (DBA) with 4 years of experience optimizing database systems.",
            "Specialized in server maintenance, database migrations, security, and indexing.",
            "",
            "## Technical Skills",
            "Databases: Oracle DB, Microsoft SQL Server, PostgreSQL, MySQL",
            "Skills: Performance tuning, backup and recovery, replication, partitioning, SQL scripts",
            "Tools: Git, Linux, Oracle Enterprise Manager",
            "",
            "## Experience",
            "Database Administrator at HealthData Services (2022 - Present)",
            "- Maintained health records databases ensuring 99.99% system uptime.",
            "- Tuned slow queries and designed indices, improving search operations by 35%.",
            "- Managed backup strategies, disaster recovery drills, and secure user access.",
            "",
            "## Education",
            "B.S. in Computer Engineering - Ohio State University"
        ]
    },
    {
        "filename": "james_smith_tableau_specialist.pdf",
        "name": "James Smith",
        "email": "james.s@example.com",
        "phone": "+1-555-555-0133",
        "content": [
            "## Professional Summary",
            "Business Analyst and Tableau Specialist with 3 years of experience. Experienced in visual styling,",
            "dashboard design, and reporting metrics. Expert in formatting Excel spreadsheets.",
            "",
            "## Technical Skills",
            "Visualization Tools: Tableau, Excel (Pivot Tables, charts, macros), PowerPoint",
            "Languages: Basic SQL, HTML",
            "Methodologies: Agile, Business requirements gathering, client documentation",
            "",
            "## Experience",
            "Business Analyst at ConsultingPartners (2023 - Present)",
            "- Created executive Tableau dashboard mockups based on client requirements.",
            "- Gathered requirements from stakeholders and wrote detailed user stories.",
            "- Cleaned customer lists in Excel using formulas and deduplication rules.",
            "",
            "## Education",
            "Bachelor of Business Administration (B.B.A.) - University of Georgia"
        ]
    },
    {
        "filename": "amanda_martinez_ml_engineer.pdf",
        "name": "Amanda Martinez",
        "email": "amanda.m@example.com",
        "phone": "+1-555-555-0177",
        "content": [
            "## Professional Summary",
            "Machine Learning Engineer with 2 years of experience building and deploying deep learning models.",
            "Focused on computer vision and generative AI applications. Proficient in PyTorch and TensorFlow.",
            "",
            "## Technical Skills",
            "Languages: Python, C++",
            "Frameworks: PyTorch, TensorFlow, OpenCV",
            "Libraries: Numpy, Scipy, Hugging Face, transformers",
            "Concepts: Deep Learning, CNNs, Transformers, model quantization, LLMs",
            "",
            "## Experience",
            "ML Engineer at VisionTech (2024 - Present)",
            "- Trained convolutional neural networks for object detection and image segmentation.",
            "- Deployed deep learning models to edge devices using ONNX and PyTorch Mobile.",
            "- Preprocessed unstructured image datasets using Python custom scripts.",
            "",
            "## Education",
            "M.S. in Artificial Intelligence - Carnegie Mellon University"
        ]
    },
    {
        "filename": "john_doe_marketing.pdf",
        "name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+1-555-555-0111",
        "content": [
            "## Professional Summary",
            "Digital Marketing Specialist with 3 years of experience. Skilled in search engine optimization,",
            "Google Analytics tracking, email campaigns, and content writing.",
            "",
            "## Technical Skills",
            "Tools: Google Analytics, Google Ads, HubSpot, MailChimp, Excel (basic formulas)",
            "Skills: SEO, copywriting, conversion rate optimization, campaign tracking, content marketing",
            "",
            "## Experience",
            "Marketing Coordinator at MediaAgency (2023 - Present)",
            "- Managed social media ads, improving click-through rate by 15%.",
            "- Tracked campaign metrics using Google Analytics and formatted monthly performance decks.",
            "- Wrote copy for blog posts and managed customer newsletter distributions.",
            "",
            "## Education",
            "B.A. in Communications - Boston University"
        ]
    },
    {
        "filename": "jane_miller_designer.pdf",
        "name": "Jane Miller",
        "email": "jane.m@example.com",
        "phone": "+1-555-555-0166",
        "content": [
            "## Professional Summary",
            "Graphic Designer and UI/UX Designer with 4 years of experience delivering branding solutions.",
            "Specialized in color theory, typographic layouts, and interactive user interfaces.",
            "",
            "## Technical Skills",
            "Software: Adobe Photoshop, Illustrator, InDesign, Figma, Sketch",
            "Skills: Wireframing, brand identity, vector drawing, visual composition, layout design",
            "",
            "## Experience",
            "Graphic Designer at CreativeStudio (2022 - Present)",
            "- Designed layout assets for digital ads and print magazines.",
            "- Created Figma wireframes and interactive prototypes for web redesigns.",
            "- Managed company brand style guides and collaborated with developers.",
            "",
            "## Education",
            "Bachelor of Fine Arts (B.F.A.) in Graphic Design - Rhode Island School of Design"
        ]
    },
    {
        "filename": "robert_wilson_mech_engineer.pdf",
        "name": "Robert Wilson",
        "email": "robert.w@example.com",
        "phone": "+1-555-555-0100",
        "content": [
            "## Professional Summary",
            "Mechanical Design Engineer with 3 years of experience. Proficient in computer-aided design (CAD)",
            "software, manufacturing protocols, and finite element analysis (FEA).",
            "",
            "## Technical Skills",
            "Design Tools: SolidWorks, AutoCAD, CATIA, MATLAB",
            "Core Competencies: Product prototyping, material selection, sheet metal design, FEA simulation",
            "",
            "## Experience",
            "Mechanical Engineer at PrecisionMachining (2023 - Present)",
            "- Modeled complex engine assemblies using SolidWorks and drafted production drawings.",
            "- Performed structural analysis using FEA to identify stress points in load-bearing brackets.",
            "- Coordinated with assembly floor staff to troubleshoot manufacturing tolerance errors.",
            "",
            "## Education",
            "B.S. in Mechanical Engineering - Penn State University"
        ]
    }
]

if __name__ == "__main__":
    print("Generating 10 sample resumes in 'resumes/' folder...")
    # Clear old PDFs first if they exist to prevent mixing
    for file in os.listdir("resumes"):
        if file.endswith(".pdf") and not file.startswith("Madan"):
            try:
                os.remove(os.path.join("resumes", file))
            except Exception:
                pass
                
    for candidate in candidates:
        create_resume_pdf(
            candidate["filename"],
            candidate["name"],
            candidate["email"],
            candidate["phone"],
            candidate["content"]
        )
    print("10 sample resumes generated successfully.")
