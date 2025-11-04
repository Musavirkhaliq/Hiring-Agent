"""Main script for resume ranking agent."""
import os
from dotenv import load_dotenv
from services.pdf_extractor import load_resumes_from_folder
from services.gemini_agent import ResumeRankingAgent
from services.excel_exporter import export_to_excel


def main():
    """Run the resume ranking agent."""
    print("=" * 60)
    print("Resume Ranking Agent - Powered by Gemini AI")
    print("=" * 60)
    
    # Load environment variables
    load_dotenv()
    
    # Load resumes from folder
    print("\n📁 Loading resumes from 'resumes/' folder...")
    resumes = load_resumes_from_folder("resumes")
    
    if not resumes:
        print("\n⚠️  No resumes found. Please add PDF files to the 'resumes/' folder.")
        return
    
    print(f"\n✓ Loaded {len(resumes)} resume(s)")
    
    # Get job description from user
    print("\n" + "=" * 60)
    print("Enter the job description/requirements:")
    print("(Press Enter twice when done)")
    print("=" * 60)
    
    lines = []
    while True:
        line = input()
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    
    job_description = "\n".join(lines).strip()
    
    if not job_description:
        print("\n⚠️  No job description provided. Exiting.")
        return
    
    # Get question type from user
    print("\n" + "=" * 60)
    print("Select Interview Question Type:")
    print("=" * 60)
    print("1. Mixed (Technical + Behavioral) [Default]")
    print("2. Technical Only")
    print("3. Behavioral Only")
    print("4. Coding/Programming")
    print("5. Situational/Scenario-Based")
    print("=" * 60)
    
    question_type_map = {
        "1": "mixed",
        "2": "technical",
        "3": "behavioral",
        "4": "coding",
        "5": "situational"
    }
    
    choice = input("Enter your choice (1-5) [Press Enter for default]: ").strip()
    question_type = question_type_map.get(choice, "mixed")
    
    print(f"\n✓ Selected: {question_type.capitalize()} questions")
    
    # Initialize agent and rank resumes
    try:
        agent = ResumeRankingAgent()
        results = agent.rank_resumes(resumes, job_description, question_type)
        
        # Display results
        print("\n" + "=" * 60)
        print("RANKING RESULTS")
        print("=" * 60)
        
        for rank, result in enumerate(results, 1):
            print(f"\n{rank}. {result['candidate_name']}")
            print(f"   Score: {result['match_score']}/100")
            print(f"   Rationale: {result['rationale']}")
            print(f"   File: {result['filename']}")
            print(f"   Interview Questions:")
            for i, question in enumerate(result.get('interview_questions', []), 1):
                print(f"      {i}. {question}")
        
        # Export to Excel
        export_to_excel(results, "ranked_candidates.xlsx", job_description)
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your GEMINI_API_KEY:")
        print("  export GEMINI_API_KEY='your-api-key-here'")
        print("\nOr create a .env file with:")
        print("  GEMINI_API_KEY=your-api-key-here")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()
