# Abhishek Agent

A Python agent that takes questions or topics as input and appends its thoughts to the `conversations.json` file. Uses OpenAI's API for dynamic, intelligent response generation.

## Features

- Takes questions or topics as input (via command line or interactive mode)
- Generates dynamic, thoughtful responses using OpenAI's GPT-3.5-turbo
- Falls back to static responses if OpenAI API is not available
- Appends thoughts to `conversations.json` with clear identification that they're from "abhishek"
- Includes timestamps for each entry
- Handles JSON file creation and updates gracefully

## Setup

### 1. Install Dependencies
```bash
cd abhishek
pip install -r requirements.txt
```

### 2. Set up OpenAI API Key

The agent reads the OpenAI API key from a `secrets.properties` file. This file is already created with your API key.

**File format:**
```properties
openai_api_key = "your-openai-api-key-here"
```

**Note:** The `secrets.properties` file is already configured with your API key.

### 3. Get OpenAI API Key
- Sign up at [OpenAI](https://platform.openai.com/)
- Go to API Keys section
- Create a new API key
- Copy the key and use it in the setup above

## Usage

### Method 1: Command Line Arguments
```bash
cd abhishek
python agent.py "What is the meaning of life?"
```

### Method 2: Interactive Mode
```bash
cd abhishek
python agent.py
# Then enter your question or topic when prompted
```

## Output Format

The agent adds entries to `conversations.json` in this format:

```json
[
  {
    "agent": "abhishek",
    "timestamp": "2024-01-15T10:30:45.123456",
    "input": "What is the meaning of life?",
    "thought": "I find this question deeply fascinating. It makes me think about how we each create our own meaning through our relationships, passions, and contributions to the world around us."
  }
]
```

## Requirements

- Python 3.6+
- OpenAI API key
- Dependencies listed in `requirements.txt`

## File Structure

```
abhishek/
├── agent.py              # Main agent script
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── secrets.properties   # API key file (already configured)

../conversations.json  # Output file (created automatically)
```

## Example Usage

```bash
# Navigate to the abhishek directory
cd abhishek

# The API key is already configured in secrets.properties

# Run with a specific question
python agent.py "How does artificial intelligence impact society?"

# Or run interactively
python agent.py
# Enter: "What are the benefits of renewable energy?"
```

## Fallback Mode

If the OpenAI API is not available (no API key, network issues, etc.), the agent will automatically fall back to generating static responses. You'll see a warning message when this happens.

## Error Handling

- Graceful handling of missing API keys
- Network error recovery
- JSON file corruption handling
- Clear error messages for troubleshooting

The agent will generate dynamic, thoughtful responses using OpenAI's API and append them to the conversations.json file with clear identification that the thoughts are from "abhishek". 