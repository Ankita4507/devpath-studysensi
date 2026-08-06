# DevPath StudySensi 🧠🚀

DevPath StudySensi is an automated multi-agent system that helps students create personalized learning roadmaps, checks the plans for technical accuracy, and saves the final reports directly as local files using structured agent workflows.

This project was built as part of the official **Kaggle AI Agents: Intensive Vibe Coding Capstone Project**.

## 🛠️ Project Structure
* `main.py` - Core application file orchestrating the multi-agent graph sequential workflow.
* `tools.py` - File synchronization tool for automated local markdown report persistence.

## 🚀 How to Set Up & Run Locally

### 1. Set Your Environment Variable
To keep the application secure following strict production practices, this system contains **zero hardcoded API keys**. You must configure your Gemini API credential directly into your process environment variables before executing the pipeline:

On Windows (Command Prompt):
```cmd
set GEMINI_API_KEY="your_actual_api_key_here"
python main.py
