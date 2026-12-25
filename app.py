import uuid
import streamlit as st
from typing import TypedDict
from pydantic import BaseModel,Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command
from dotenv import load_dotenv
import os
load_dotenv()

#model=ChatGoogleGenerativeAI(model='gemini-2.5-flash',api_key=os.getenv('GEMINI_API_KEY'))
model = ChatGoogleGenerativeAI(model='gemini-3.8-flash', api_key=os.getenv('GEMINI_API_KEY'))

class Change(BaseModel):
    old:str=Field(description='one line copied exactly from the resume')
    new:str=Field(description='improved version of that line that should add in the resume and adds value to the resume')


class Changes(BaseModel):
    changes:list[Change]=Field(description='Up to 5 lines edit with this job')


structure_llm=model.with_structured_output(Changes)


class State(TypedDict):
    resume:str
    jd:str
    changes:list
    final_resume:str


def suggest(state:State):
    prompt=f"""
Suggest up to 5 resume line edits for this job.
Rules:
- 'old' must be copied exactly from the resume.
- 'new' may only rephrase facts already in the resume.
- Never add a skill, tool, task or number that is not in the resume,
  even if the job description asks for it.

RESUME:
{state['resume']}

JOB:
{state['jd']}
"""
    result=structure_llm.invoke(prompt)
    return{'changes':[c.model_dump() for c in result.changes  if c.old in state['resume']]}
    
def review(state:State):
    approves=interrupt(state['changes'])
    text=state['resume']

    for c in approves:
        text=text.replace(c['old'],c['new'])

    return {'final_resume':text}


def build_graph():
    g=StateGraph(State)
    g.add_node('suggest',suggest)
    g.add_node('review',review)

    #Adding Edges
    g.add_edge(START,'suggest')
    g.add_edge('suggest','review')
    g.add_edge('review',END)

    return g.compile(checkpointer=InMemorySaver())

## UI Code

st.set_page_config(page_title='Resume Tailor Project')


if 'graph' not in st.session_state:
    st.session_state.graph=build_graph()
graph=st.session_state.graph

resume=st.text_area('Past the resume here',height=250)
jd_text=st.text_area('Paste Job description',height=250)

if st.button('Tailor Resume'):
    if not resume or not jd_text:
        st.warning('One of the boxes is empty')
    else:
        st.session_state.id=str(uuid.uuid4())
        config={'configurable':{'thread_id':st.session_state.id}}
        with st.spinner('Asking Gemini...'):
            st.session_state.result=graph.invoke({'resume':resume,'jd':jd_text},config=config)
        st.write(st.session_state.result)     # temporary: shows what the graph returned

if 'result' in st.session_state:
    result=st.session_state.result
    config={'configurable':{'thread_id':st.session_state.id}}

    if '__interrupt__' in result:
        approves=[]
        for i ,c in enumerate(result['__interrupt__'][0].value):
            st.write(f"Old -- {c['old']}")
            st.write(f"New -- {c['new']}")

            if st.checkbox('Approve',key=f'{st.session_state.id}--{i}'):
                approves.append(c)

        if st.button('Apply'):
            st.session_state.result=graph.invoke(Command(resume=approves),config=config)
            st.rerun()
    else:
        st.text_area('Tailored resume', result['final_resume'], height=300)












