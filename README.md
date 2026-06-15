# Week 2 Research Agent

## Overview

This project is a research agent built as part of Week 2 of the GenAI track. The agent can search the web, read web pages, discover research papers, and answer user questions using information collected from multiple sources.

The project uses OpenRouter for language model access, Serper for web search, Trafilatura for extracting webpage content, and AlphaXiv MCP for discovering academic papers.

## Features

* Multi-turn chatbot
* Tool calling and agent loop
* Web search using Serper API
* Web page content extraction using Trafilatura
* Research paper discovery using AlphaXiv MCP
* Terminal User Interface (TUI) using Textual
* Conversation history support

## Files

* `build1_custom_tools.py` – Custom tool calling implementation
* `build2_sdk_tools.py` – SDK-based tool calling
* `build3_tui.py` – Terminal User Interface
* `agent.py` – Main research agent
* `alphaxiv_search_cli.py` – AlphaXiv MCP paper search
* `mcp_test.py` – MCP connection testing

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API keys:

```env
OPENROUTER_API_KEY=your_key
SERPER_API_KEY=your_key
```

## Run

Run the chatbot:

```bash
python agent.py
```

Run AlphaXiv paper search:

```bash
python alphaxiv_search_cli.py "large language models"
```
