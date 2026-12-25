import uuid
import streamlit as st
from typing import TypedDict
from pydantic import BaseModel,Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command
import os

model=ChatGoogleGenerativeAI(model='gemini-2.5-flash',api_key=os.getenv('GEMINI_API_KEY'))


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
Suggest up to 5 resume line edits for this job. \n
old must be copied exactly from the resume. Do not invent anything.\n
RESUME:\n{state['resume']}\nJOB:\n{state['jd']}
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





