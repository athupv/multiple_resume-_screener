import re
from typing import List


SKILLS_DICTIONARY = [

    "python", "javascript", "typescript", "java", "c++", "c#", "ruby", "go", "golang", "rust", "php", "scala", "kotlin", "swift", "objective-c", "perl", "r", "matlab", "c", "html", "css", "sql", "nosql",

    "fastapi", "django", "flask", "pyramid", "tornado", "react", "angular", "vue", "next.js", "nuxt.js", "svelte", "express", "nest.js", "spring", "spring boot", "laravel", "rails", "asp.net", "net core", "jquery", "bootstrap", "tailwind", "pandas", "numpy", "scipy", "scikit-learn", "tensorflow", "pytorch", "keras", "spacy", "nltk", "opencv",

    "postgresql", "postgres", "mysql", "sqlite", "mongodb", "redis", "cassandra", "elasticsearch", "mariadb", "oracle", "mssql", "dynamodb", "neo4j", "firebase",

    "aws", "amazon web services", "azure", "gcp", "google cloud", "docker", "kubernetes", "k8s", "jenkins", "gitlab", "github actions", "circleci", "ansible", "terraform", "vagrant", "prometheus", "grafana", "nginx", "apache", "linux", "unix", "bash", "shell",

    "git", "github", "bitbucket", "jira", "confluence", "trello", "postman", "swagger", "graphql", "rest", "soap", "grpc", "webpack", "vite", "npm", "yarn", "pip", "poetry", "conda", "celery", "rabbitmq", "kafka",

    "agile", "scrum", "kanban", "ci/cd", "continuous integration", "continuous deployment", "devops", "mlops", "microservices", "soa", "restful", "oop", "tdd", "bdd", "system design", "data structures", "algorithms", "machine learning", "deep learning", "artificial intelligence", "ai", "nlp", "natural language processing", "computer vision", "cv", "data science", "data engineering", "big data", "hadoop", "spark", "hive", "blockchain", "iot", "testing", "manual testing", "automation testing", "selenium"
]

def extract_skills(text: str) -> List[str]:
    """
    Extracts skills from a text using word boundaries and custom symbol rules.
    Handles symbols like C++, C#, .NET, Node.js properly.
    """
    if not text:
        return []
    
    normalized_text = f" {text.lower()} "

    normalized_text = re.sub(r'\s+', ' ', normalized_text)
    
    extracted = set()
    for skill in SKILLS_DICTIONARY:
        escaped_skill = re.escape(skill)


        pattern = rf"(?<![a-zA-Z0-9]){escaped_skill}(?![a-zA-Z0-9])"
        if re.search(pattern, normalized_text):
            extracted.add(skill)
            

    if "postgres" in extracted:
        extracted.add("postgresql")
        extracted.discard("postgres")
    if "golang" in extracted:
        extracted.add("go")
        extracted.discard("golang")
        
    return sorted(list(extracted))
