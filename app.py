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


class Changes(BaseModel):
    old:str=Field(description='one line copied exactly from the resume')
    new:str=Field(description='improved version of that line that should add in the resume and adds value to the resume')


class Changes(BaseModel):
    changes:list[Changes]=Field(description='Up to 5 lines edit with this job')


llm=model.with_structured_output(Changes)


class State(TypedDict):
    resume:str
    jd:str
    changes:list
    final_resume:str


def suggest(state:State):




def build_graph():
    g=StateGraph(State)
    g.add_node('suggest',suggest)
    g.add_node('')




