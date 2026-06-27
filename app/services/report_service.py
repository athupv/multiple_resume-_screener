import csv
import io
from typing import List, Dict, Any

def generate_csv_report(ranking_results: List[Dict[str, Any]]) -> str:
    """
    Generates a CSV formatted string containing the detailed ranking of candidate match scores.
    """
    output = io.StringIO()

    writer = csv.writer(output, lineterminator='\n')
    
    writer.writerow([
        "Rank", "Candidate Name", "Email", "Phone", "Experience (Years)", 
        "Skills Score (Max 50)", "Experience Score (Max 20)", "Education Score (Max 10)", 
        "Cert/Tools Score (Max 10)", "Similarity Score (Max 10)", "Total Score (Max 100)", 
        "Matched Skills", "Missing Skills"
    ])
    
    for i, res in enumerate(ranking_results, start=1):
        score = res["score"]
        writer.writerow([
            i,
            res.get("full_name") or "N/A",
            res.get("email") or "N/A",
            res.get("phone") or "N/A",
            res.get("experience_years") or 0.0,
            score.get("skill_score") or 0.0,
            score.get("experience_score") or 0.0,
            score.get("education_score") or 0.0,
            score.get("cert_score") or 0.0,
            score.get("similarity_score") or 0.0,
            score.get("total_score") or 0.0,
            score.get("matched_skills") or "",
            score.get("missing_skills") or ""
        ])
        
    return output.getvalue()
