# 🤖 Multi-Agent Conversation System

A sophisticated multi-agent conversation system where two AI agents (Abhishek and Sunny) engage in intelligent discussions and reach unanimous conclusions on various topics.

## 🌟 Features

### 🎯 **Smart Choice Detection**
- Automatically detects choice-based questions (PS5 vs Xbox, Coffee vs Tea, etc.)
- Provides definitive answers for comparison questions
- Reaches unanimous conclusions between agents

### 🤖 **Two Distinct Agents**
- **Abhishek**: Thoughtful and decisive agent who initiates discussions
- **Sunny**: Friendly and insightful agent who contributes to conversations
- Both agents use OpenAI's GPT-3.5-turbo for dynamic responses

### 💬 **Intelligent Conversation Flow**
1. User initiates conversation with a topic
2. Abhishek starts the discussion with initial thoughts
3. Sunny contributes to the discussion
4. Agents continue back-and-forth until unanimous conclusion
5. Real-time conversation updates in `conversations.json`

### 🎮 **Choice-Based Questions**
Perfect for questions like:
- "What is better PS5 or Xbox?"
- "Which is better: coffee or tea?"
- "Should I choose Mac or Windows?"
- "Which programming language is better: Python or JavaScript?"

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd master-mind
   ```

2. **Install dependencies**
   ```bash
   pip install --break-system-packages openai
   ```

3. **Set up API keys**
   Create `secrets.properties` in the root directory:
   ```properties
   openai_api_key = "your-openai-api-key-here"
   ```

### Usage

#### 🎯 **Choice Questions** (Get definitive answers)
```bash
python conversation_orchestrator.py "What is better PS5 or Xbox?"
python conversation_orchestrator.py "Which is better: coffee or tea?"
python conversation_orchestrator.py "Should I choose Mac or Windows?"
```

#### 💭 **Discussion Questions** (Get thoughtful analysis)
```bash
python conversation_orchestrator.py "What is the meaning of life?"
python conversation_orchestrator.py "How can we improve education?"
python conversation_orchestrator.py "What are the benefits of remote work?"
```

#### 🧹 **Utility Commands**
```bash
# Clear conversation history
python clear_conversations.py --force

# View conversation statistics
python clear_conversations.py --stats

# Get help
python clear_conversations.py --help
```

## 📁 Project Structure

```
master-mind/
├── abhishek/                 # Abhishek agent
│   ├── agent.py             # Main agent logic
│   ├── README.md            # Agent documentation
│   ├── requirements.txt     # Dependencies
│   └── secrets.properties   # API keys (not in repo)
├── sunny/                   # Sunny agent
│   ├── agent.py             # Main agent logic
│   ├── README.md            # Agent documentation
│   ├── requirements.txt     # Dependencies
│   ├── contribute.py        # Contribution script
│   └── secrets.properties   # API keys (not in repo)
├── conversation_orchestrator.py  # Main orchestrator
├── clear_conversations.py       # Utility script
├── conversations.json            # Conversation history
├── secrets.properties           # Root API keys
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

## 🔧 Configuration

### API Keys
The system uses OpenAI's API for generating responses. Create a `secrets.properties` file:

```properties
openai_api_key = "sk-your-openai-api-key-here"
```

### Agent Behavior
- **Choice Questions**: Agents make definitive decisions
- **Discussion Questions**: Agents provide thoughtful analysis
- **Response Length**: All responses are limited to one sentence
- **Conclusion Detection**: Automatic detection of unanimous agreement

## 📊 Example Output

### Choice Question Example
```
🤖 Multi-Agent Conversation System
==================================================
📝 Topic: What is better PS5 or Xbox?
🎯 Goal: Reach unanimous conclusion
🔄 Max Messages: 50
==================================================

👤 User initiated conversation about: What is better PS5 or Xbox?

🤖 Abhishek starting the discussion...
✅ Thought from abhishek generated
📝 Input: What is better PS5 or Xbox?
💭 Thought: PS5.

============================================================
📝 CURRENT CONVERSATION:
============================================================
 1. 🤖 ABHISHEK: PS5.
============================================================

--- Message 2 ---
☀️  Sunny contributing to the discussion...
✅ Sunny's response: Absolutely, I agree! The PS5's exclusive titles and innovative controller make it the superior choice.

🎯 CONCLUSION REACHED!
Both agents have reached a unanimous conclusion.

✅ Conversation completed with 2 messages!
🎯 Both agents reached a unanimous conclusion.
📄 Check conversations.json for the full conversation history.
```

## 🛠️ Development

### Adding New Agents
1. Create a new directory for the agent
2. Implement the agent class with required methods:
   - `process_input(topic)`
   - `contribute_to_discussion()`
   - `find_latest_conversation()`
3. Update the orchestrator to include the new agent

### Modifying Agent Behavior
- Edit the prompt templates in `agent.py` files
- Adjust the `max_tokens` parameter for response length
- Modify the `temperature` parameter for creativity

### Customizing Conclusion Detection
- Edit the `detect_conclusion()` function in `conversation_orchestrator.py`
- Add new conclusion indicators
- Adjust the agreement thresholds

## 🔒 Security

- API keys are stored in `secrets.properties` (not committed to Git)
- `.gitignore` excludes sensitive files
- Backup system for conversation history

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 🐛 Troubleshooting

### Common Issues

**ModuleNotFoundError: No module named 'openai'**
```bash
pip install --break-system-packages openai
```

**API Key Issues**
- Ensure `secrets.properties` exists in the root directory
- Verify your OpenAI API key is valid
- Check that you have sufficient API credits

**Conversation Not Appending**
- Clear conversations: `python clear_conversations.py --force`
- Check file permissions for `conversations.json`

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the agent documentation in `abhishek/README.md` and `sunny/README.md`
3. Create an issue in the repository

---

**Built with ❤️ using Python and OpenAI's GPT-3.5-turbo** 