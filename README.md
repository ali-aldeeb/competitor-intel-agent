AI-Powered Competitor Intelligence System
Overview

This project implements an advanced Multi-Agent system designed for automated competitor analysis and market research. Built on top of the LangGraph framework, the system orchestrates specialized AI agents that perform real-time web research, strategic SWOT analysis, and executive reporting with an integrated self-correction mechanism.
Core Architecture

The system utilizes a Directed Acyclic Graph (DAG) with conditional routing to manage the research lifecycle:

    Planning & Research: Leverages Tavily Search API to gather live market data and news.

    Strategic Analysis: Processes raw data into a structured SWOT matrix (Strengths, Weaknesses, Opportunities, Threats).

    Executive Reporting: Synthesizes analysis into a professional strategic summary.

    Self-Correction Loop: A dedicated Critic node evaluates report quality. If information is insufficient, the system autonomously triggers a new research cycle to fill the gaps.

Technical Stack

    Orchestration: LangGraph

    LLM Framework: LangChain

    Language Models: OpenAI GPT-4o / GPT-4o-mini (Configurable)

    Search Engine: Tavily AI

    API Framework: FastAPI

    Persistence Layer: SQLite (using LangGraph Checkpointers)

    Environment Management: Python-Dotenv

Directory Structure

    app/main.py: REST API entry point and server configuration.

    app/graph.py: StateGraph definition, node connections, and persistence logic.

    app/nodes.py: Implementation of individual agent behaviors and logic.

    app/schema.py: Data models and State definitions for cross-node consistency.

    app/prompts.py: Centralized management of system instructions and agent personas.

Prerequisites

Ensure the following libraries are installed:

    langgraph

    langchain-openai

    fastapi

    uvicorn

    python-dotenv

    langgraph-checkpoint-sqlite

Installation and Setup

    Clone the repository to your local machine.

    Install the required dependencies: pip install -r requirements.txt

    Create a .env file in the root directory and provide your credentials:

        OPENAI_API_KEY

        TAVILY_API_KEY

        LLM_MODEL_NAME (Optional, defaults to gpt-4o)

    Execute the application: python -m app.main

Usage

Once the server is running, access the interactive Swagger UI at http://127.0.0.1:8000/docs. You can submit a competitor's name and target market to receive a comprehensive, data-driven strategic report. The system maintains conversation history via thread_id, allowing for stateful interactions.