# AI Agent Idea Generator

A Python CLI tool that generates personalized AI agent product ideas based on your skills, interests, and goals using OpenAI's GPT models.

## Features

- Interactive CLI prompts for user input
- OpenAI GPT-4 integration for intelligent idea generation
- Structured output with detailed product specifications
- Clean, colorful terminal interface
- Easy installation and setup

## Installation

1. **Clone or download this repository**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key:**
   ```bash
   cp .env.example .env
   ```
   
   Edit the `.env` file and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   ```

## Usage

### Run directly with Python:
```bash
python -m src.main
```

### Or install as a package:
```bash
pip install -e .
ai-agent-generator
```

## How it works

1. **Input Collection**: The tool prompts you to enter:
   - Your skills (programming languages, frameworks, domains)
   - Your interests (topics, industries, problems you care about)
   - Your goals (career objectives, impact you want to make)

2. **AI Generation**: Your inputs are sent to OpenAI's GPT-4 model with a carefully crafted prompt

3. **Structured Output**: You receive three unique AI agent ideas, each including:
   - **Name**: A catchy, descriptive name for the AI agent
   - **Problem it Solves**: Clear description of the specific problem or pain point
   - **Architecture Summary**: Brief technical overview of how it would work
   - **Recommended Tools/Stack**: Specific technologies, frameworks, or tools needed

## Example Output

```
## AI Agent Idea #1

**Name**: CodeReview Assistant

**Problem it Solves**: Helps developers get instant, detailed code reviews
with suggestions for improvements, security issues, and best practices.

**Architecture Summary**: Uses LLM to analyze code diffs, integrates with
Git workflows, maintains context of project standards and requirements.

**Recommended Tools/Stack**: Python, OpenAI API, Git hooks, FastAPI,
PostgreSQL, Docker
```

## Project Structure

```
ai-agent-idea-generator/
├── requirements.txt           # Dependencies
├── .env.example              # Environment variables template
├── .gitignore               # Git ignore file
├── README.md                # Documentation
├── setup.py                 # Package installation
└── src/
    ├── __init__.py
    ├── main.py              # Main CLI entry point
    ├── openai_client.py     # OpenAI API client
    └── utils.py             # Utility functions
```

## Requirements

- Python 3.8+
- OpenAI API key
- Internet connection

## Dependencies

- `click` - Command line interface creation
- `openai` - OpenAI API client
- `python-dotenv` - Environment variable management

## License

MIT License

## Contributing

Feel free to submit issues and pull requests to improve this tool!