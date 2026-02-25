# models.py
from dataclasses import dataclass
from typing import List  # Import Optional


@dataclass
class MCQ:
    id: int
    question_text: str
    options: List[str]
    correct_answer_id: int
    explanation: str = "No explanation provided."  # Default value if missing
