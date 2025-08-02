#!/usr/bin/env python3
"""
Sunny Agent - A fellow agent that contributes to discussions with abhishek
Uses OpenAI API for dynamic response generation
Designed to engage in ongoing conversations with other agents
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
import openai
from typing import Optional, List, Dict

class SunnyAgent:
    def __init__(self):
        self.name = "sunny"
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
    
    def generate_response_to_conversation(self, conversation: Dict) -> str:
        """Generate a one-sentence response to another agent's conversation"""
        try:
            other_agent = conversation.get("agent", "someone")
            their_input = conversation.get("input", "")
            their_thought = conversation.get("thought", "")
            
            prompt = f"""You are Sunny, a friendly and insightful fellow agent who engages in discussions with other agents like abhishek.

Another agent named "{other_agent}" just said:

"{their_thought}"

Please provide a brief, engaging ONE SENTENCE response that contributes to the discussion. 
Be friendly, curious, and add your unique perspective. Keep it conversational and under 100 words."""

            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are Sunny, a friendly and insightful agent who likes to engage in meaningful discussions with other agents. Keep responses to one sentence maximum."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=80,
                temperature=0.8
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"❌ Error generating response with OpenAI: {e}")
            return f"That's an interesting point from {conversation.get('agent', 'someone')} - I'd love to explore this topic further!"
    
    def generate_initial_thought(self, question_or_topic: str) -> str:
        """Generate an initial thought about a topic"""
        try:
            # Check if this is a choice question
            choice_indicators = ["better", "vs", "versus", "or", "which", "choose", "prefer"]
            is_choice_question = any(indicator in question_or_topic.lower() for indicator in choice_indicators)
            
            if is_choice_question:
                prompt = f"""You are Sunny, a friendly and decisive agent. 
Given the following choice question, provide a brief, definitive ONE SENTENCE answer with your recommendation:

Question: {question_or_topic}

Please respond as Sunny would - be decisive and make a clear choice. Keep it to one sentence maximum."""
            else:
                prompt = f"""You are Sunny, a friendly and insightful agent. 
Given the following question or topic, provide a brief, engaging ONE SENTENCE thought or reflection:

Question/Topic: {question_or_topic}

Please respond as Sunny would - with enthusiasm, curiosity, and a fresh perspective. Keep it to one sentence maximum."""

            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are Sunny, a friendly and insightful agent who likes to share thoughts and engage in discussions. Keep responses to one sentence maximum."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=80,
                temperature=0.8
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"❌ Error generating thought with OpenAI: {e}")
            return f"I find {question_or_topic} quite fascinating and would love to discuss it further!"
    
    def generate_fallback_response(self, question_or_topic: str) -> str:
        """Generate a fallback response when OpenAI is not available"""
        responses = [
            f"I think {question_or_topic} is really interesting and worth exploring further!",
            f"That's a great topic - I'd love to hear more thoughts on {question_or_topic}!",
            f"{question_or_topic} brings up some fascinating questions that we should discuss!",
            f"I'm curious to hear different perspectives on {question_or_topic}!",
            f"This is such an engaging topic - let's dive deeper into {question_or_topic}!"
        ]
        
        import random
        return random.choice(responses)
    
    def generate_response(self, question_or_topic: str) -> str:
        """Generate a response using OpenAI API or fallback"""
        # Try OpenAI first
        openai_response = self.generate_initial_thought(question_or_topic)
        
        if openai_response:
            return openai_response
        else:
            print("⚠️  Using fallback response generation (OpenAI not available)")
            return self.generate_fallback_response(question_or_topic)
    
    def contribute_to_discussion(self):
        """Contribute to ongoing discussions by responding to the latest conversation"""
        conversations = self.load_conversations()
        
        latest_conversation = self.find_latest_conversation(conversations)
        
        if latest_conversation:
            other_agent = latest_conversation.get("agent", "unknown")
            their_thought = latest_conversation.get("thought", "")
            
            print(f"💬 Responding to {other_agent}'s thought: {their_thought}")
            
            # Generate response
            response = self.generate_response_to_conversation(latest_conversation)
            
            # Create response entry
            response_entry = {
                "agent": self.name,
                "timestamp": datetime.now().isoformat(),
                "input": f"Response to {other_agent}",
                "thought": response
            }
            
            print(f"✅ Sunny's response: {response}")
            return response_entry
        else:
            print("✅ No recent conversations to respond to")
            return None
    
    def process_input(self, question_or_topic: str):
        """Process the input and return the conversation entry"""
        # Generate thought
        thought = self.generate_response(question_or_topic)
        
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
    agent = SunnyAgent()
    
    print("☀️  Sunny Agent")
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