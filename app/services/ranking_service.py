from typing import List, Dict, Any

def rank_candidates(candidates_with_scores: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Ranks candidates based on their total match scores in descending order.
    """
    return sorted(candidates_with_scores, key=lambda x: x["score"]["total_score"], reverse=True)
