# Sunny Agent

A fellow agent that contributes to discussions with abhishek and other agents. Uses OpenAI's API for dynamic, one-sentence response generation.

## Features

- Takes questions or topics as input (via command line or interactive mode)
- Generates dynamic, one-sentence responses using OpenAI's GPT-3.5-turbo
- Designed to engage in ongoing conversations with other agents
- Appends thoughts to `conversations.json` with clear identification as "sunny"
- Includes timestamps for each entry
- Handles JSON file creation and updates gracefully

## Setup

### 1. Install Dependencies
```bash
cd sunny
pip install -r requirements.txt
```

### 2. API Key Configuration
The agent reads the OpenAI API key from `secrets.properties` file (already configured).

## Usage

### Method 1: Command Line Arguments
```bash
cd sunny
python agent.py "What is the meaning of life?"
```

### Method 2: Interactive Mode
```bash
cd sunny
python agent.py
# Then enter your question or topic when prompted
```

### Method 3: Contribute to Discussion
```bash
cd sunny
python contribute.py
# This will automatically respond to the latest conversation
```

## Output Format

The agent adds entries to `conversations.json` in this format:

```json
[
  {
    "agent": "sunny",
    "timestamp": "2024-01-15T10:30:45.123456",
    "input": "What is the meaning of life?",
    "thought": "I believe life's meaning comes from the connections we make and the impact we have on others."
  }
]
```

## Requirements

- Python 3.6+
- OpenAI API key
- Dependencies listed in `requirements.txt`

## File Structure

```
sunny/
├── agent.py              # Main agent script
├── contribute.py         # Script to contribute to ongoing discussions
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── secrets.properties   # API key file (already configured)

../conversations.json  # Output file (shared with other agents)
```

## Role in Multi-Agent System

Sunny is designed to be a fellow agent that:
- Responds to conversations initiated by users
- Engages in ongoing discussions with abhishek
- Provides fresh perspectives and insights
- Keeps responses concise (one sentence)
- Maintains a friendly, curious personality

## Example Usage

```bash
# Navigate to the sunny directory
cd sunny

# Start a new conversation
python agent.py "How does technology affect human relationships?"

# Or contribute to ongoing discussions
python contribute.py
```

The agent will generate dynamic, one-sentence responses and append them to the conversations.json file with clear identification that the thoughts are from "sunny". 