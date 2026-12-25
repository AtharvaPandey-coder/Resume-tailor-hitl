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

## Problems faced and fixes
| Problem | Fix |
|---|---|
| AI added claims not in the resume (such as LangChain) | Stricter prompt and field description |
| "API key required" error | Set up the API key correctly |
| Old model name (`gemini-2.5-flash`) | Changed to `gemini-3.8-flash` |
| Suggestions would vanish on Streamlit reruns | Saved the result in `st.session_state` |
| Two classes had the same name | Renamed to `Change` and `Changes` |
| State key didn't match the returned key | Used `final_resume` in both |

## Before and after (one test resume)
| Before | After |
|---|---|
| "...Google Gemini, and LangChain to automate response generation." | "Developed a chatbot using Python and Gemini." |
| "...optimizing feature selection and model evaluation metrics." | "Developed a predictive model for house prices." |

## Limitations
- Text input only
- Paused runs are lost when the app restarts
- Tested on only one resume and job description
- The AI can still make things up, so check every suggestion

## Future improvements
- Truth check node
- Redo with feedback
- Testing on more resumes
- PDF upload

## Future improvements
- Truth check node
- Redo with feedback
- Testing on more resumes
- PDF upload
