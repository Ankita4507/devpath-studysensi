import os
import asyncio
from google import genai
from google.genai import types
from tools import save_study_plan

# 1. Grab the key directly from environment variables
api_key = os.environ.get("GEMINI_API_KEY")

# 2. Check if it's missing or accidentally left as the placeholder text
if not api_key or api_key == "YOUR_API_KEY_HERE":
    raise ValueError("Error: Valid GEMINI_API_KEY not found in environment!")

# Initialize the official unified Gemini client wrapper safely
client = genai.Client(api_key=api_key)

class StudySensiOrchestrator:
    """
    Implements a multi-agent architectural graph workflow using structured steps
    to process upskilling plans and trigger secure storage tools.
    """
    def __init__(self, filename: str):
        self.filename = filename
        
    async def run_workflow(self, student_goal: str) -> str:
        # Agent Step 1: Execute the Educational Goal Planner node
        print("🧠 Node 1: Running the GoalPlanner agent...")
        planner_prompt = (
            f"You are a Senior Academic Advisor in Computer Science. Take the student's learning goal:\n"
            f"'{student_goal}'\n"
            f"Break it down into a highly actionable, 3-step structured milestone roadmap blueprint."
        )
        
        planner_response = client.models.generate_content(
            # Change this line under Node 2 to match Node 1
            model='gemini-flash-latest',
            contents=planner_prompt,
        )
        generated_plan = planner_response.text
        print("✅ GoalPlanner finished generating the roadmap framework.\n")
        
        # Agent Step 2: Execute the Technical Auditor node chained with custom tools
        print("🔍 Node 2: Chaining data to the TechAuditor agent...")
        auditor_prompt = (
            f"You are a strict Technical Code Reviewer and Evaluator. Review this educational roadmap:\n\n"
            f"{generated_plan}\n\n"
            f"Refine it by adding a specific mock interview test question or practical coding prompt "
            f"for each of the steps. Return the final comprehensive text output clearly."
        )
        
        auditor_response = client.models.generate_content(
            model='gemini-flash-latest',
            contents=auditor_prompt,
        )
        final_blueprint = auditor_response.text
        print("✅ TechAuditor completed the technical review evaluation.\n")
        
        # Tool Step 3: Call your verified secure local storage tool
        print("💾 Action: Executing file synchronization tool...")
        tool_status = save_study_plan(filename=self.filename, content=final_blueprint)
        print(tool_status)
        
        return final_blueprint

def run_upskilling_pipeline():
    print("🚀 Initiating DevPath Multi-Agent Workflow pipeline...\n")
    
    sample_goal = "Mastering binary tree traversals and resolving many-to-many database relationships."
    sample_file = "dsa_database_milestones.md"
    
    # Instantiate and execute the core application engine block
    orchestrator = StudySensiOrchestrator(filename=sample_file)
    
    # Run the asynchronous graph loop workflow
    asyncio.run(orchestrator.run_workflow(student_goal=sample_goal))
    
    print("\n🏁 Workflow completed successfully! Your Kaggle capstone project files are ready.")

if __name__ == "__main__":
    run_upskilling_pipeline()
