"""Constants for the resume ranking system."""

# Default evaluation weights (must sum to 100)
DEFAULT_WEIGHTS = {
    "skills": 30,
    "education": 20,
    "experience": 20,
    "achievements": 15,
    "certifications": 10,
    "cultural_fit": 5
}

# Question types
QUESTION_TYPES = {
    "mixed": "Mixed (Technical + Behavioral)",
    "technical": "Technical Only",
    "behavioral": "Behavioral Only",
    "coding": "Coding/Programming",
    "situational": "Situational/Scenario-Based"
}
