import os

def save_study_plan(filename: str, updates: str) -> str:
    """
    Safely saves or updates a student's technical study milestones and progress
    logs onto the local disk workspace.
    """
    # Security Guardrail: Prevent directory traversal attacks
    safe_filename = os.path.basename(filename)
    if not safe_filename.endswith(('.md', '.txt')):
        safe_filename += "_study_plan.md"
        
    log_directory = "./workspace_logs"
    os.makedirs(log_directory, exist_ok=True)
    
    file_path = os.path.join(log_directory, safe_filename)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(updates)
        
    return f"✨ Success: Progress synced securely to tracking log at {file_path}"