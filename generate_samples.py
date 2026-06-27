import os
import fitz
import docx

def create_pdf_resume(filepath, name, content):
    doc = fitz.open()
    page = doc.new_page()
    

    y = 50

    page.insert_text((50, y), name, fontsize=18, color=(0.1, 0.1, 0.5))
    y += 40
    
    for line in content.split("\n"):
        if not line.strip():
            y += 10
            continue
        page.insert_text((50, y), line, fontsize=10)
        y += 15
        if y > 750:
            page = doc.new_page()
            y = 50
            
    doc.save(filepath)
    doc.close()

def create_docx_resume(filepath, name, content):
    doc = docx.Document()
    doc.add_heading(name, level=0)
    for line in content.split("\n"):
        if line.strip():
            doc.add_paragraph(line)
    doc.save(filepath)


SAMPLES = [
    {
        "name": "Alice Smith",
        "format": "pdf",
        "content": """
Alice Smith
Senior Python Developer
Email: alice.smith@example.com | Phone: 555-0100
Address: San Francisco, CA

Professional Summary:
Backend Engineer with 5 years of experience developing high-performing APIs and software architectures. Specializing in Python, Django, SQL databases and AWS cloud management.

Education:
Master of Science in Computer Science - Stanford University (2020 - 2022)
Bachelor of Science in Engineering - UC Berkeley (2016 - 2020)

Skills:
Languages: Python, JavaScript, SQL, Bash
Frameworks: Django, Flask, FastAPI
Databases: PostgreSQL, MySQL, Redis
Tools: AWS, Docker, Git, Jira, CI/CD

Work History:
Senior Software Engineer - TechCorp (2022 - Present)
- Architected core microservices in Python and Django.
- Managed deployments on AWS using Docker.
Software Developer - DevSolutions (2020 - 2022)
- Built REST APIs and worked with SQL queries optimization.
"""
    },
    {
        "name": "Bob Jones",
        "format": "docx",
        "content": """
Bob Jones
Frontend Developer
Email: bob.jones@example.com | Phone: 555-0101
Portfolio: github.com/bobjones

Summary:
Motivated Frontend Developer with 3 years of experience crafting modern, responsive web user interfaces. Deeply familiar with React, JavaScript, HTML5, CSS3, and Tailwind.

Education:
Bachelor of Science in Computer Science - Oregon State (2017 - 2021)

Experience:
Web UI Engineer - CreativeWeb (2021 - Present)
- Created interactive interfaces using React and TypeScript.
- Styled layouts using CSS variables and Tailwind.
- Implemented state management using Redux.

Skills:
React, Angular, JavaScript, TypeScript, CSS, HTML, Tailwind, Git, Webpack.
"""
    },
    {
        "name": "Carol White",
        "format": "pdf",
        "content": """
Carol White
DevOps Engineer
Email: carol.white@example.com | Phone: 555-0102

Summary:
Infrastructure and Automation specialist with 8 years of experience. Expert in managing Kubernetes clusters, cloud environments, and pipeline automation tools.

Education:
Bachelor of Technology in IT - Georgia Tech (2012 - 2016)

Experience:
Lead DevOps Engineer - CloudSystems (2020 - Present)
- Maintained Kubernetes production clusters on AWS.
- Standardized pipelines with GitLab CI/CD and Jenkins.
Site Reliability Engineer - TargetApps (2016 - 2020)
- Configured Linux servers, Bash shell scripts, and Terraform.

Skills:
AWS, Terraform, Kubernetes, Docker, Linux, Bash, Git, Ansible, Jenkins, Prometheus, Grafana.
"""
    },
    {
        "name": "David Green",
        "format": "docx",
        "content": """
David Green
Data Scientist & AI Specialist
Email: david.green@example.com | Phone: 555-0103

Summary:
Data Scientist holding a PhD in Statistics with 2 years of industry experience. Passionate about machine learning, natural language processing (NLP), and big data analytics.

Education:
PhD in Statistics - University of Michigan (2018 - 2022)
Master of Science in Mathematics - UT Austin (2016 - 2018)

Experience:
Data Scientist - IntellectAI (2022 - Present)
- Designed predictive machine learning models in Python.
- Extracted and processed textual data using spaCy and NLP techniques.

Skills:
Python, Pandas, NumPy, Scikit-learn, TensorFlow, PyTorch, SQL, Jupyter, Spark, NLP, Machine Learning.
"""
    },
    {
        "name": "Eva Brown",
        "format": "pdf",
        "content": """
Eva Brown
Backend API Developer
Email: eva.brown@example.com | Phone: 555-0104

Summary:
Software Engineer with 4 years of experience building modern backend services. Proficient in FastAPI, Python, PostgreSQL database management, and Docker containers.

Education:
Bachelor of Science in Software Engineering - Boston University (2016 - 2020)

Experience:
API Developer - CoreSystems (2020 - Present)
- Designed asynchronous microservices with FastAPI and Python.
- Managed relational tables using PostgreSQL and cached data in Redis.
- Automated testing and code integration with GitHub Actions.

Skills:
Python, FastAPI, SQL, PostgreSQL, Redis, Docker, Git, RESTful APIs, pytest.
"""
    },
    {
        "name": "Frank Black",
        "format": "docx",
        "content": """
Frank Black
QA Automation Engineer
Email: frank.black@example.com | Phone: 555-0105

Summary:
Quality Assurance Engineer with 6 years of experience in manual and automation testing. Expert at building automated testing frameworks using Selenium, Java, and Jenkins.

Education:
Bachelor of Science - Rutgers University (2014 - 2018)

Experience:
QA Lead - SecureApp Corp (2020 - Present)
- Developed testing scripts with Selenium and Java.
- Tracked defects in Jira and worked closely in Agile sprint cycles.

Skills:
Automation testing, manual testing, Selenium, Java, SQL, Jira, Agile, Jenkins, testing.
"""
    },
    {
        "name": "Grace Miller",
        "format": "pdf",
        "content": """
Grace Miller
Product Owner & Agile Leader
Email: grace.miller@example.com | Phone: 555-0106

Summary:
Dynamic Product Manager with 7 years of experience steering cross-functional software teams. Proven track record in Agile execution, product lifecycle management, and sprint planning.

Education:
Master of Business Administration (MBA) - Columbia University (2018 - 2020)
Bachelor of Arts - NYU (2013 - 2017)

Experience:
Product Manager - BigTech Corp (2020 - Present)
- Led development sprints in Agile scrum framework.
- Managed product backlogs and roadmap inside Jira.

Skills:
Agile, Scrum, Kanban, Jira, Confluence, Product Management, System Design, Communication.
"""
    },
    {
        "name": "Henry Wilson",
        "format": "docx",
        "content": """
Henry Wilson
Junior Systems Engineer
Email: henry.wilson@example.com | Phone: 555-0107

Summary:
Recent graduate and systems engineer with 1 year of programming experience. Strong skills in C++, algorithms, data structures, and Unix Linux internals.

Education:
Bachelor of Science in Engineering - University of Washington (2021 - 2025)

Experience:
Intern Developer - MicroDevices (2024 - 2025)
- Optimized data structures and algorithms in C++.
- Maintained core logic modules on Linux.

Skills:
C++, Linux, Bash, Algorithms, Data Structures, Git.
"""
    },
    {
        "name": "Ivy Taylor",
        "format": "pdf",
        "content": """
Ivy Taylor
Principal Software Architect
Email: ivy.taylor@example.com | Phone: 555-0108

Summary:
Veteran Backend Architect with 10 years of experience designing scalable distributed networks. Expert in Python, FastAPI, advanced SQL databases, Docker, and AWS.

Education:
Master of Computer Science - MIT (2014 - 2016)
Bachelor of Science in CS - Cornell University (2010 - 2014)

Experience:
Staff Architect - NetScale (2018 - Present)
- Authored RESTful APIs using Python, FastAPI, and PostgreSQL.
- Orchestrated cloud servers on AWS and managed container nodes.

Skills:
Python, FastAPI, SQL, PostgreSQL, Docker, AWS, system design, Git, redis, kubernetes.
"""
    },
    {
        "name": "Jack Davis",
        "format": "docx",
        "content": """
Jack Davis
JavaScript Developer
Email: jack.davis@example.com | Phone: 555-0109

Summary:
Web developer with 4 years of experience building responsive pages. Extensive frontend capabilities in Angular, JavaScript, TypeScript, CSS, and HTML.

Education:
Bachelor of Arts in Web Design - ASU (2016 - 2020)

Experience:
Web Designer - PixelStudio (2020 - Present)
- Integrated complex components inside Angular.
- Designed CSS layouts, animation assets, and cleaned source code.

Skills:
Angular, JavaScript, TypeScript, CSS, HTML, Git, responsive design.
"""
    },
    {
        "name": "Karen Martinez",
        "format": "pdf",
        "content": """
Karen Martinez
Full Stack Engineer
Email: karen.martinez@example.com | Phone: 555-0110

Summary:
Full Stack Developer with 6 years of experience. Expert in full-stack Python architectures (Django) and modern frontend interfaces (React).

Education:
Master of Science in Software Systems - University of Texas (2018 - 2020)
Bachelor of Science - Texas A&M (2014 - 2018)

Experience:
Full Stack Developer - SynergyApps (2020 - Present)
- Wrote robust frontend layouts in React.
- Configured backend APIs and servers using Django and PostgreSQL.

Skills:
Python, Django, React, JavaScript, SQL, PostgreSQL, Docker, AWS, Git.
"""
    },
    {
        "name": "Leo Clark",
        "format": "docx",
        "content": """
Leo Clark
Cloud & Infrastructure Engineer
Email: leo.clark@example.com | Phone: 555-0111

Summary:
DevOps professional with 5 years of experience automating system delivery. Specialist in AWS cloud hosting, Git version control, Python scripts, and Kubernetes containers.

Education:
Bachelor of Science in IT - Penn State (2016 - 2020)

Experience:
Infrastructure Engineer - WebHosting Corp (2020 - Present)
- Standardized code compilation and delivery pipeline using Jenkins CI/CD.
- Configured cloud servers on AWS.

Skills:
DevOps, AWS, Kubernetes, Git, Python, Jenkins, Docker, Bash.
"""
    }
]

def main():
    target_dir = "uploads/sample_resumes"
    os.makedirs(target_dir, exist_ok=True)
    
    print(f"Generating 12 mock resumes in '{target_dir}'...")
    
    for item in SAMPLES:
        name = item["name"]
        fmt = item["format"]
        filename = f"{name.lower().replace(' ', '_')}_resume.{fmt}"
        filepath = os.path.join(target_dir, filename)
        
        print(f"- Creating {filename}...")
        if fmt == "pdf":
            create_pdf_resume(filepath, name, item["content"])
        else:
            create_docx_resume(filepath, name, item["content"])
            
    print("Success! Generated 10+ mock resumes for batch testing.")

if __name__ == "__main__":
    main()
