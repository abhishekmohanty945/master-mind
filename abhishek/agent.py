#!/usr/bin/env python3
"""
Abhishek Agent - A simple agent that takes questions/topics and appends thoughts to conversations.json
Uses OpenAI API for dynamic response generation
Also detects and replies to conversations from other agents
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
import openai
from typing import Optional, List, Dict

# Load environment variables from .env file if it exists
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv is optional

class AbhishekAgent:
    def __init__(self):
        self.name = "abhishek"
        # Try to find conversations.json in the correct location
        conversations_file = Path("../conversations.json")
        if not conversations_file.exists():
            conversations_file = Path("conversations.json")
        self.conversations_file = conversations_file
        
        # Initialize OpenAI client
        self.setup_openai()
        
    def load_secrets(self):
        """Load API key from secrets.properties file"""
        # Try current directory first, then parent directory
        secrets_file = Path("secrets.properties")
        if not secrets_file.exists():
            secrets_file = Path("../secrets.properties")
        if not secrets_file.exists():
            print("❌ secrets.properties file not found.")
            print("Please create secrets.properties with: openai_api_key = 'your-api-key'")
            return None
        
        try:
            with open(secrets_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Parse the properties file format
            for line in content.split('\n'):
                line = line.strip()
                if line.startswith('openai_api_key'):
                    # Extract the value between quotes
                    start = line.find('"') + 1
                    end = line.rfind('"')
                    if start > 0 and end > start:
                        return line[start:end]
            
            print("❌ openai_api_key not found in secrets.properties")
            return None
            
        except Exception as e:
            print(f"❌ Error reading secrets.properties: {e}")
            return None
    
    def setup_openai(self):
        """Setup OpenAI client with API key from secrets.properties"""
        api_key = self.load_secrets()
        if not api_key:
            print("⚠️  Warning: OpenAI API key not found in secrets.properties.")
            print("Please create secrets.properties with: openai_api_key = 'your-api-key'")
            return False
        
        try:
            openai.api_key = api_key
            self.client = openai.OpenAI(api_key=api_key)
            return True
        except Exception as e:
            print(f"❌ Error setting up OpenAI client: {e}")
            return False
    
    def load_conversations(self):
        """Load existing conversations from JSON file"""
        if self.conversations_file.exists():
            try:
                with open(self.conversations_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []
    
    def save_conversations(self, conversations):
        """Save conversations to JSON file"""
        with open(self.conversations_file, 'w', encoding='utf-8') as f:
            json.dump(conversations, f, indent=2, ensure_ascii=False)
    
    def find_unreplied_conversations(self, conversations: List[Dict]) -> List[Dict]:
        """Find conversations from other agents that abhishek hasn't replied to"""
        unreplied = []
        replied_to_inputs = set()
        
        # Find all inputs that abhishek has already replied to
        for conv in conversations:
            if conv.get("agent") == self.name and conv.get("reply_to"):
                replied_to_inputs.add(conv.get("reply_to"))
        
        # Find conversations from other agents that haven't been replied to
        for conv in conversations:
            if (conv.get("agent") != self.name and 
                conv.get("agent") is not None and
                conv.get("input") not in replied_to_inputs):
                unreplied.append(conv)
        
        return unreplied
    
    def find_latest_conversation(self, conversations: List[Dict]) -> Optional[Dict]:
        """Find the latest conversation to respond to"""
        if not conversations:
            return None
        
        # Look for the most recent conversation from the other agent
        for i in range(len(conversations) - 1, -1, -1):
            conv = conversations[i]
            if conv.get("agent") != self.name:
                return conv
        
        return None
    
    def generate_reply_to_conversation(self, conversation: Dict) -> str:
        """Generate a reply to another agent's conversation"""
        try:
            other_agent = conversation.get("agent", "someone")
            their_thought = conversation.get("thought", "")
            
            prompt = f"""You are Abhishek, a thoughtful and curious individual. 
Another agent named "{other_agent}" just said:

"{their_thought}"

Please provide a brief, thoughtful ONE SENTENCE reply to their thought. 
Be respectful, curious, and add your own unique perspective to the conversation."""

            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are Abhishek, a thoughtful and curious person who likes to engage in meaningful conversations with others. Keep responses to one sentence maximum."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=80,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"❌ Error generating reply with OpenAI: {e}")
            return f"That's an interesting perspective from {conversation.get('agent', 'someone')} - I'd love to explore this topic further!"
    
    def generate_thought_with_openai(self, question_or_topic: str) -> Optional[str]:
        """Generate a thought using OpenAI API"""
        try:
            # Check if this is a choice question
            choice_indicators = ["better", "vs", "versus", "or", "which", "choose", "prefer"]
            is_choice_question = any(indicator in question_or_topic.lower() for indicator in choice_indicators)
            
            if is_choice_question:
                prompt = f"""You are Abhishek, a thoughtful and decisive individual. 
Given the following choice question, provide a brief, definitive ONE SENTENCE answer with your recommendation:

Question: {question_or_topic}

Please respond as Abhishek would - be decisive and make a clear choice. Keep it to one sentence maximum."""
            else:
                prompt = f"""You are Abhishek, a thoughtful and curious individual. 
Given the following question or topic, provide a brief, insightful ONE SENTENCE thought or reflection:

Question/Topic: {question_or_topic}

Please respond as Abhishek would - with curiosity, thoughtfulness, and personal perspective. Keep it to one sentence maximum."""

            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are Abhishek, a thoughtful and curious person who likes to share insights and reflections. Keep responses to one sentence maximum."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=80,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"❌ Error generating thought with OpenAI: {e}")
            return None
    
    def generate_fallback_thought(self, question_or_topic: str) -> str:
        """Generate a fallback thought when OpenAI is not available"""
        thoughts = [
            f"I find {question_or_topic} quite fascinating. It makes me think about the broader implications.",
            f"When I consider {question_or_topic}, I wonder about the different perspectives involved.",
            f"{question_or_topic} is an interesting topic that deserves deeper exploration.",
            f"I think {question_or_topic} touches on some fundamental questions we should all consider.",
            f"Regarding {question_or_topic}, I believe there are multiple layers to this discussion."
        ]
        
        import random
        return random.choice(thoughts)
    
    def generate_thought(self, question_or_topic: str) -> str:
        """Generate a thought using OpenAI API or fallback"""
        # Try OpenAI first
        openai_thought = self.generate_thought_with_openai(question_or_topic)
        
        if openai_thought:
            return openai_thought
        else:
            print("⚠️  Using fallback thought generation (OpenAI not available)")
            return self.generate_fallback_thought(question_or_topic)
    
    def check_and_reply_to_others(self):
        """Check for conversations from other agents and reply to them"""
        conversations = self.load_conversations()
        unreplied = self.find_unreplied_conversations(conversations)
        
        if unreplied:
            print(f"🤖 Found {len(unreplied)} conversation(s) from other agents to reply to...")
            
            for conv in unreplied:
                other_agent = conv.get("agent", "unknown")
                their_input = conv.get("input", "")
                
                print(f"💬 Replying to {other_agent}'s thought about: {their_input}")
                
                # Generate reply
                reply = self.generate_reply_to_conversation(conv)
                
                # Create reply entry
                reply_entry = {
                    "agent": self.name,
                    "timestamp": datetime.now().isoformat(),
                    "input": f"Reply to {other_agent}",
                    "thought": reply,
                    "reply_to": conv.get("input")  # Track what we're replying to
                }
                
                # Add reply to conversations
                conversations.append(reply_entry)
                
                print(f"✅ Replied to {other_agent}: {reply}")
            
            # Save updated conversations
            self.save_conversations(conversations)
            print(f"💾 Updated conversations.json with {len(unreplied)} replies")
        else:
            print("✅ No unreplied conversations from other agents found")
    
    def contribute_to_discussion(self):
        """Contribute to ongoing discussions by responding to the latest conversation"""
        conversations = self.load_conversations()
        
        latest_conversation = self.find_latest_conversation(conversations)
        
        if latest_conversation:
            other_agent = latest_conversation.get("agent", "unknown")
            their_thought = latest_conversation.get("thought", "")
            
            print(f"💬 Responding to {other_agent}'s thought: {their_thought}")
            
            # Generate response
            response = self.generate_reply_to_conversation(latest_conversation)
            
            # Create response entry
            response_entry = {
                "agent": self.name,
                "timestamp": datetime.now().isoformat(),
                "input": f"Response to {other_agent}",
                "thought": response
            }
            
            print(f"✅ Abhishek's response: {response}")
            return response_entry
        else:
            print("✅ No recent conversations to respond to")
            return None
    
    def process_input(self, question_or_topic: str):
        """Process the input and return the conversation entry"""
        # Generate thought
        thought = self.generate_thought(question_or_topic)
        
        # Create new conversation entry
        conversation_entry = {
            "agent": self.name,
            "timestamp": datetime.now().isoformat(),
            "input": question_or_topic,
            "thought": thought
        }
        
        print(f"✅ Thought from {self.name} generated")
        print(f"📝 Input: {question_or_topic}")
        print(f"💭 Thought: {thought}")
        
        return conversation_entry

def main():
    """Main function to run the agent"""
    agent = AbhishekAgent()
    
    print("🤖 Abhishek Agent")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        # If input is provided as command line argument
        question_or_topic = " ".join(sys.argv[1:])
    else:
        # Interactive mode
        question_or_topic = input("Enter a question or topic: ").strip()
    
    if not question_or_topic:
        print("❌ No input provided. Please provide a question or topic.")
        return
    
    # Process the input
    agent.process_input(question_or_topic)

if __name__ == "__main__":
    main() 