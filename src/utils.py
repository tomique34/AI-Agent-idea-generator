import click

def display_welcome():
    """Display welcome message and instructions"""
    click.echo("=" * 60)
    click.echo(click.style("🤖 AI Agent Idea Generator", fg='blue', bold=True))
    click.echo("=" * 60)
    click.echo("This tool will help you generate AI agent product ideas")
    click.echo("based on your skills, interests, and goals.\n")

def get_user_input():
    """Collect user input through interactive prompts"""
    click.echo(click.style("Let's get started! Please provide the following information:\n", fg='green'))
    
    skills = click.prompt(
        click.style("What are your skills? (programming languages, frameworks, domains)", fg='cyan'),
        type=str
    )
    
    interests = click.prompt(
        click.style("What are your interests? (topics, industries, problems you care about)", fg='cyan'),
        type=str
    )
    
    goals = click.prompt(
        click.style("What are your goals? (career objectives, impact you want to make)", fg='cyan'),
        type=str
    )
    
    return {
        'skills': skills.strip(),
        'interests': interests.strip(),
        'goals': goals.strip()
    }

def display_loading():
    """Display loading message"""
    click.echo("\n" + click.style("🔄 Generating AI agent ideas...", fg='yellow'))
    click.echo("This may take a few moments.\n")

def display_results(ideas_text):
    """Display the generated AI agent ideas"""
    click.echo(click.style("✨ Here are your AI agent ideas:", fg='green', bold=True))
    click.echo("=" * 60)
    click.echo(ideas_text)
    click.echo("=" * 60)
    click.echo(click.style("Happy building! 🚀", fg='blue', bold=True))

def display_error(error_message):
    """Display error message"""
    click.echo(click.style(f"❌ Error: {error_message}", fg='red', bold=True))
    click.echo("Please check your configuration and try again.")