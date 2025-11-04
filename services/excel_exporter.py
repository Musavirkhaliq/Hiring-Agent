"""Export ranking results to Excel."""
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from datetime import datetime


def export_to_excel(results, output_file="ranked_candidates.xlsx", job_description=""):
    """Export ranking results to Excel file.
    
    Args:
        results: List of dicts with candidate data
        output_file: Output Excel filename
        job_description: Job description to include in header
    """
    wb = Workbook()
    ws = wb.active
    ws.title = "Ranked Candidates"
    
    # Add header with job description
    if job_description:
        ws.merge_cells('A1:F1')
        ws['A1'] = f"Job Requirements: {job_description[:200]}..."
        ws['A1'].font = Font(bold=True, size=11)
        ws['A1'].alignment = Alignment(wrap_text=True)
        start_row = 3
    else:
        start_row = 1
    
    # Column headers
    headers = ["Rank", "Candidate Name", "Match Score", "Rationale", "Interview Questions", "Source File"]
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=start_row, column=col_idx, value=header)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Add data rows
    for rank, result in enumerate(results, 1):
        row = start_row + rank
        ws.cell(row=row, column=1, value=rank)
        ws.cell(row=row, column=2, value=result.get("candidate_name", "Unknown"))
        ws.cell(row=row, column=3, value=result.get("match_score", 0))
        ws.cell(row=row, column=4, value=result.get("rationale", ""))
        
        # Format interview questions as numbered list
        questions = result.get("interview_questions", [])
        questions_text = "\n".join([f"{i}. {q}" for i, q in enumerate(questions, 1)])
        ws.cell(row=row, column=5, value=questions_text)
        
        ws.cell(row=row, column=6, value=result.get("filename", ""))
        
        # Wrap text for rationale and questions
        ws.cell(row=row, column=4).alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(row=row, column=5).alignment = Alignment(wrap_text=True, vertical="top")
    
    # Adjust column widths
    ws.column_dimensions['A'].width = 8
    ws.column_dimensions['B'].width = 25
    ws.column_dimensions['C'].width = 12
    ws.column_dimensions['D'].width = 50
    ws.column_dimensions['E'].width = 60
    ws.column_dimensions['F'].width = 30
    
    # Save workbook
    wb.save(output_file)
    print(f"\n✓ Results exported to {output_file}")
