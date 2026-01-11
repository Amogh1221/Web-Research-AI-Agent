# Web Research AI Agent 🤖

A local AI agent built with **LangChain** and **Ollama** that acts as a web researcher. It utilizes the **Qwen2.5:3b** model to answer user questions by fetching up-to-date information from Arxiv papers and web content.

## 🚀 Features

- **Local LLM Execution**: Uses [Ollama](https://ollama.com/) to run the Qwen2.5 model locally for privacy and speed.
- **Arxiv Integration**: Searches for and retrieves summaries of scientific papers from Arxiv.
- **Web Content Scraping**: Fetches and extracts readable text from webpages to provide factual context.
- **Agentic Workflow**: Utilizes LangChain's agent framework to decide when to use tools to verify information.

## 🛠️ Prerequisites

1. **Python 3.8+**
2. **Ollama**: Download and install from [ollama.com](https://ollama.com/).
3. **Qwen2.5 Model**: Pull the specific model used in the code:
   ```bash
   ollama pull qwen2.5:3b
   ```

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-name>
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv myenv
   # Windows
   myenv\Scripts\activate
   # Mac/Linux
   source myenv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. **Start Ollama**: Ensure the Ollama service is running in the background.

2. **Option A: Run the Streamlit Web App**:
   Launch the interactive web interface:
   ```bash
   streamlit run app.py
   ```
   This will open the application in your browser where you can chat with the agent.

3. **Option B: Run the Notebook**:
   Open the Jupyter Notebook `web_search_AI_Agent.ipynb` and run the cells.
   
   The agent is initialized with the following tools:
   - `search_web`: External search for information.
   - `search_arxiv`: Access to scientific papers.

   **Example Query in Notebook:**
   ```python
   response = agent.invoke({
       "messages": [
           ("user", "can you explain the architecture of Transformer")
       ]
   })
   print(response["messages"][-1].content)
   ```

## 🧩 Project Structure

- `app.py`: Streamlit web application.
- `web_search_AI_Agent.ipynb`: Main notebook containing the agent logic and tool definitions.
- `requirements.txt`: List of Python dependencies.
- `.env`: Configuration file for environment variables (if needed).

---
**Note**: This project requires an active internet connection for the tools (Arxiv and Web requests) to function correctly.
