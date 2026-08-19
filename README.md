# 🤖 Tool-Using AI Agent with LangGraph & Groq

A simple **tool-using AI agent** built with **LangGraph, LangChain, and Groq**. The project demonstrates how an LLM-based agent can interact with external tools to perform tasks such as mathematical calculations.

## 🚀 Overview

This project implements a **ReAct-style AI agent** that can use a custom calculator tool when required.

The agent is powered by the `openai/gpt-oss-20b` model through Groq and uses LangGraph's prebuilt ReAct agent architecture.

### Architecture

```text
User Query
    ↓
LangGraph ReAct Agent
    ↓
Groq LLM
    ↓
Tool Selection
    ↓
Calculator Tool
    ↓
Final Response
```

## ✨ Features

* 🤖 LLM-powered AI agent
* 🔧 Custom tool integration using LangChain
* 🧠 ReAct-style agent architecture using LangGraph
* ⚡ Groq-powered inference
* 🧮 Calculator tool for mathematical expressions
* 🔐 Environment variable support with `python-dotenv`
* ❌ Basic error handling for invalid mathematical expressions

## 🛠️ Tech Stack

* **Python**
* **LangChain**
* **LangGraph**
* **Groq**
* **GPT-OSS-20B**
* **python-dotenv**

## 📁 Project Structure

```text
.
├── agent.py
├── .env
└── README.md
```

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <repository-name>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install langchain-groq langchain-core langgraph python-dotenv
```

### 4. Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your `.env` file or expose your API key publicly.

### 5. Run the agent

```bash
python agent.py
```

## 🧮 Example

The current implementation sends the following query to the agent:

```text
What is 125 * 24?
```

The agent can use the calculator tool to perform the calculation and return the result.

## 🔍 How It Works

### 1. Load environment variables

The project uses `python-dotenv` to load configuration such as the Groq API key.

### 2. Create the calculator tool

A custom LangChain tool is defined to accept a mathematical expression and return its calculated value.

```python
@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression."""
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid mathematical expression"
```

### 3. Initialize the LLM

The project uses Groq through LangChain:

```python
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)
```

### 4. Create the agent

The calculator is registered as an available tool:

```python
tools = [calculator]

agent = create_react_agent(
    model=llm,
    tools=tools
)
```

### 5. Send a query

The user question is passed to the agent using LangGraph's message-based interface.

## 🎯 Learning Objectives

This project is useful for understanding:

* LLM tool calling
* AI agents
* ReAct agent architecture
* LangGraph agent workflows
* LangChain tools
* Connecting LLMs with external functions
* Groq-based LLM inference
* Environment variable management

## 🔮 Future Improvements

Possible extensions include:

* Add web search as an additional tool
* Add a Python code execution tool
* Add a database query tool
* Add conversational memory
* Build a Streamlit interface
* Add multiple specialized tools
* Implement tool-call logging
* Add input validation instead of unrestricted `eval()`
* Create a multi-agent workflow using LangGraph

## ⚠️ Security Note

The calculator currently uses Python's `eval()` to evaluate expressions. While convenient for this demonstration, unrestricted `eval()` can be unsafe with untrusted input.

For a production application, replace it with a safer mathematical expression parser or strictly validate permitted operations.

## 📌 Project Status

**Status:** Learning / Prototype

This project is intended as a compact demonstration of **LLM agents and tool calling** using the LangGraph ecosystem.
