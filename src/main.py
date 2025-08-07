#!/usr/bin/env python3

import sys
import click
from .openai_client import OpenAIClient
from .utils import (
    display_welcome,
    get_user_input,
    display_loading,
    display_results,
    display_error
)

@click.command()
def main():
    """AI Agent Idea Generator - Generate AI agent product ideas based on your skills, interests, and goals."""
    try:
        display_welcome()
        
        user_input = get_user_input()
        
        display_loading()
        
        client = OpenAIClient()
        ideas = client.generate_ai_agent_ideas(user_input)
        
        display_results(ideas)
        
    except ValueError as e:
        display_error(str(e))
        click.echo(click.style("💡 Tip: Make sure to set your OPENAI_API_KEY in a .env file", fg='yellow'))
        sys.exit(1)
    except Exception as e:
        display_error(str(e))
        sys.exit(1)

if __name__ == '__main__':
    main()