# Resume Tailor with Approval Board

A human-in-the-loop AI agent that suggests resume edits for a job description.
**Nothing changes until you approve it.**
## Features
- Suggests up to 5 line edits for a job description
- Shows each old line with its new version
- Applies only the changes you approve
- Hides suggestions whose original line isn't in your resume
- Uses Pydantic for structured output

## How it works
```
START → suggest → review (pause) → END
```
1. **suggest:** Gemini proposes line edits.
2. **review:** `interrupt()` pauses the graph.
3. **Approve:** you tick the edits you want.
4. **Apply:** `Command(resume=...)` continues the graph and replaces those lines.

A checkpointer (`InMemorySaver`) and a `thread_id` remember the paused run.

## Tech stack
Python, LangGraph, Gemini, Pydantic, Streamlit

## Setup
```
pip install streamlit langgraph langchain-google-genai pydantic python-dotenv
```
Create a `.env` file:
```
GEMINI_API_KEY=your_key_here
```
Run:
```
streamlit run app.py
```
