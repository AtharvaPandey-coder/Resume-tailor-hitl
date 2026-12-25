import uuid
import streamlit as st
from typing import TypedDict
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command



class State(TypedDict):
    resume:str
    jd:str
    changes:list
    final_resume:str









