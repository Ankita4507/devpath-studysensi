# DevPath & StudySensi: Intelligent Technical Upskilling Agent

DevPath & StudySensi is a multi-agent workflow architecture built using the official Google GenAI SDK. It helps engineering students systematically map out milestones for complex computer science topics (like data structures and database systems) while evaluating logic correctness and logging study trajectory profiles securely.

## 🛠️ Core Agent Architecture & Concepts Used
1. **Multi-Agent Chaining Pipeline:** Utilizes a sequential execution architecture where a domain planner node outputs strategic learning modules, which are then parsed dynamically by a code reviewer node.
2. **Model Integration:** Leverages the robust execution capabilities of `gemini-2.5-flash`.
3. **Secure Workspace Tools:** Invokes a secure file synchronization function with strict input handling to record target progress markers locally.

## 🚀 How to Run Locally
1. Clone this repository.
2. Set your API Key: `$env:GEMINI_API_KEY="your_api_key"`
3. Install dependencies and execute:
   ```bash
   pip install google-genai
   python main.py