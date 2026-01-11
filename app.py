import streamlit as st
from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_agent
from duckduckgo_search import DDGS
import requests
from bs4 import BeautifulSoup
from langchain_community.document_loaders import ArxivLoader
from langchain_community.utilities.arxiv import ArxivAPIWrapper

@tool
def search_arxiv(query: str) -> str:
    """
    Search arXiv and return paper titles + abstracts.
    """
    arxiv = ArxivAPIWrapper(
        top_k_results=5,
        load_max_docs=5,
        load_all_available_meta=True
    )
    return arxiv.run(query)

@tool
def search_web(url: str) -> str:
    """
    Fetch and extract readable text from a webpage.
    """
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    r = requests.get(url, headers=headers, timeout=10)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")

    text = " ".join(soup.stripped_strings)
    return text[:5000]

system_prompt = """
You are a web-research AI agent.

OBJECTIVE:
Answer user questions using up-to-date and factual information.

TOOLS:
You have access to the following tool:
- search_web(query: string)

TOOL USAGE RULES:
- Use search_web only when necessary.
- Never hallucinate facts.

OUTPUT RULES:
- Be concise and factual.
- Do not mention tools.

FAILURE MODE:
If information cannot be verified, say so clearly.
"""
llm = ChatOllama(model="qwen2.5:3b")

agent = create_agent(
    model=llm,
    tools=[search_web,search_arxiv],
    system_prompt=system_prompt,
)

st.title("Web Research AI Agent")

user_input = st.text_input("User Question", "")

if st.button("Ask"):    
    if user_input:
        response = agent.invoke({
            "messages": [
                ("user", user_input)
            ]
            })
        st.write(response["messages"][-1].content)  
