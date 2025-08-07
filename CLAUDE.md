# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

### Setup and Installation
```bash
# Install dependencies (requires virtual environment activation)
pip install -r requirements.txt

# Install as editable package
pip install -e .
```

### Running the Application
```bash
# Run directly with Python module
python -m src.main

# Run as installed CLI tool (after pip install -e .)
ai-agent-generator
```

### Environment Setup
```bash
# Copy environment template and configure API key
cp .env.example .env
# Edit .env file to add: OPENAI_API_KEY=your_actual_api_key_here
```

## Architecture

This is a Python CLI application that generates AI agent product ideas using OpenAI's GPT models. The architecture follows a modular design:

### Core Components

**src/main.py** - CLI entry point using Click framework. Orchestrates the user interaction flow: welcome → input collection → API call → results display. Error handling focuses on API key validation and OpenAI service errors.

**src/openai_client.py** - OpenAI API integration wrapper. Contains the core prompt engineering logic with a structured system prompt that ensures consistent output format (Name, Problem, Architecture, Tools/Stack). Uses GPT-4 with specific temperature and token limits for reliable idea generation.

**src/utils.py** - Terminal UI utilities providing colorized output and interactive prompts. Handles user input validation and formats the generated ideas for terminal display.

### Key Integration Points

The application flow is: CLI → User Input Collection → OpenAI Client → Formatted Output. The OpenAI client expects a dictionary with 'skills', 'interests', and 'goals' keys, which are incorporated into a structured prompt template.

### Environment Dependencies

Requires OPENAI_API_KEY environment variable. The application uses python-dotenv to load from .env file. Missing API key results in ValueError during OpenAIClient initialization.

### Package Structure

Uses setuptools with console_scripts entry point mapping `ai-agent-generator` command to `src.main:main` function. The package supports Python 3.8+ and follows standard Python packaging conventions.