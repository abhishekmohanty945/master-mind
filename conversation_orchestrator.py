#!/usr/bin/env python3
"""
Conversation Orchestrator - Manages multi-agent conversations between abhishek and sunny
Runs until both agents reach a unanimous conclusion
"""

import sys
import time
import json
import re
from pathlib import Path

# Add agent directories to path
sys.path.append(str(Path("abhishek")))
sys.path.append(str(Path("sunny")))

from abhishek.agent import AbhishekAgent
from sunny.agent import SunnyAgent

def detect_conclusion(conversations):
    """
    Detect if both agents have reached a unanimous conclusion
    Returns True if they've agreed on a final answer
    """
    if len(conversations) < 4:
        return False
    
    # Get the last few messages to analyze
    recent_messages = conversations[-4:]
    
    # Check if this is a choice-based question (PS5 vs Xbox, etc.)
    topic = conversations[0].get("input", "").lower()
    choice_indicators = ["better", "vs", "versus", "or", "which", "choose", "prefer"]
    is_choice_question = any(indicator in topic for indicator in choice_indicators)
    
    if is_choice_question:
        # For choice questions, look for definitive answers
        definitive_answers = [
            "ps5", "xbox", "playstation", "sony", "microsoft",
            "definitely", "clearly", "obviously", "without a doubt",
            "the answer is", "i recommend", "go with", "choose"
        ]
        
        definitive_count = 0
        for msg in recent_messages:
            thought = msg.get("thought", "").lower()
            for answer in definitive_answers:
                if answer in thought:
                    definitive_count += 1
                    break
        
        # Require at least 2 definitive answers for choice questions
        if definitive_count >= 2:
            return True
        
        # Also check for strong agreement on a specific choice
        agreement_phrases = [
            "i agree", "you're right", "absolutely", "definitely", 
            "completely agree", "couldn't agree more", "exactly",
            "that's correct", "you're absolutely right", "spot on"
        ]
        
        agreement_count = 0
        for msg in recent_messages:
            thought = msg.get("thought", "").lower()
            for phrase in agreement_phrases:
                if phrase in thought:
                    agreement_count += 1
                    break
        
        # For choice questions, require stronger agreement
        if agreement_count >= 3:
            return True
    
    else:
        # For non-choice questions, use the original logic
        # Look for conclusion indicators
        conclusion_indicators = [
            "agree", "conclusion", "final", "ultimately", "in summary", 
            "therefore", "thus", "hence", "so", "that's why", "clearly",
            "definitely", "certainly", "absolutely", "completely", "fully",
            "conclusively", "decisively", "unanimously", "consensus"
        ]
        
        # Check if recent messages contain conclusion language
        conclusion_count = 0
        for msg in recent_messages:
            thought = msg.get("thought", "").lower()
            for indicator in conclusion_indicators:
                if indicator in thought:
                    conclusion_count += 1
                    break
        
        # If 3 or more recent messages contain conclusion language, they've likely reached consensus
        if conclusion_count >= 3:
            return True
        
        # Also check for agreement patterns
        agreement_phrases = [
            "i agree", "you're right", "absolutely", "definitely", 
            "completely agree", "couldn't agree more", "exactly",
            "that's correct", "you're absolutely right", "spot on"
        ]
        
        agreement_count = 0
        for msg in recent_messages:
            thought = msg.get("thought", "").lower()
            for phrase in agreement_phrases:
                if phrase in thought:
                    agreement_count += 1
                    break
        
        # If there's strong agreement in recent messages
        if agreement_count >= 2:
            return True
    
    return False

def display_conversation(conversations):
    """Display the current conversation in a readable format"""
    print("\n" + "="*60)
    print("📝 CURRENT CONVERSATION:")
    print("="*60)
    
    for i, conv in enumerate(conversations, 1):
        agent_emoji = "🤖" if conv["agent"] == "abhishek" else "☀️"
        print(f"{i:2d}. {agent_emoji} {conv['agent'].upper()}: {conv['thought']}")
    
    print("="*60)

def load_conversations():
    """Load conversations from JSON file"""
    conversations_file = Path("conversations.json")
    if conversations_file.exists():
        try:
            with open(conversations_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_conversations(conversations):
    """Save conversations to JSON file"""
    conversations_file = Path("conversations.json")
    with open(conversations_file, 'w', encoding='utf-8') as f:
        json.dump(conversations, f, indent=2, ensure_ascii=False)

def run_conversation_until_conclusion(topic: str, max_messages: int = 50):
    """
    Run a conversation cycle between abhishek and sunny until they reach a unanimous conclusion
    
    Args:
        topic: The topic to discuss
        max_messages: Maximum number of messages to exchange (default 50)
    """
    
    print("🤖 Multi-Agent Conversation System")
    print("=" * 50)
    print(f"📝 Topic: {topic}")
    print(f"🎯 Goal: Reach unanimous conclusion")
    print(f"🔄 Max Messages: {max_messages}")
    print("=" * 50)
    
    # Initialize agents
    abhishek = AbhishekAgent()
    sunny = SunnyAgent()
    
    # Load existing conversations
    conversations = load_conversations()
    
    # Step 1: User initiates conversation (already done via topic parameter)
    print(f"\n👤 User initiated conversation about: {topic}")
    
    # Step 2: Abhishek starts the discussion
    print(f"\n🤖 Abhishek starting the discussion...")
    abhishek_response = abhishek.process_input(topic)
    
    # Add abhishek's response to conversations
    conversations.append({
        "agent": "abhishek",
        "timestamp": abhishek_response["timestamp"],
        "input": abhishek_response["input"],
        "thought": abhishek_response["thought"]
    })
    
    # Save and display
    save_conversations(conversations)
    display_conversation(conversations)
    
    message_count = 1
    
    # Step 3 & 4: Continue conversation until conclusion
    while message_count < max_messages:
        print(f"\n--- Message {message_count + 1} ---")
        
        # Sunny responds to abhishek
        print("☀️  Sunny contributing to the discussion...")
        # Temporarily save current conversations so sunny can find them
        save_conversations(conversations)
        sunny_response = sunny.contribute_to_discussion()
        if sunny_response:
            # Add sunny's response to conversations
            conversations.append({
                "agent": "sunny",
                "timestamp": sunny_response["timestamp"],
                "input": sunny_response["input"],
                "thought": sunny_response["thought"]
            })
            
            # Save and display
            save_conversations(conversations)
            display_conversation(conversations)
            
            message_count += 1
        else:
            print("⚠️  Sunny couldn't find a conversation to respond to")
            break
        
        # Check for conclusion after sunny's response
        if detect_conclusion(conversations):
            print(f"\n🎯 CONCLUSION REACHED!")
            print("Both agents have reached a unanimous conclusion.")
            break
        
        # Abhishek responds to sunny
        print("🤖 Abhishek responding to sunny...")
        # Temporarily save current conversations so abhishek can find them
        save_conversations(conversations)
        abhishek_response = abhishek.contribute_to_discussion()
        if abhishek_response:
            # Add abhishek's response to conversations
            conversations.append({
                "agent": "abhishek",
                "timestamp": abhishek_response["timestamp"],
                "input": abhishek_response["input"],
                "thought": abhishek_response["thought"]
            })
            
            # Save and display
            save_conversations(conversations)
            display_conversation(conversations)
            
            message_count += 1
        else:
            print("⚠️  Abhishek couldn't find a conversation to respond to")
            break
        
        # Check for conclusion after abhishek's response
        if detect_conclusion(conversations):
            print(f"\n🎯 CONCLUSION REACHED!")
            print("Both agents have reached a unanimous conclusion.")
            break
        
        # Small delay to make the conversation more natural
        time.sleep(1)
    
    if message_count >= max_messages:
        print(f"\n⏰ Maximum messages ({max_messages}) reached without conclusion.")
        print("The agents may need more time to reach consensus.")
    else:
        print(f"\n✅ Conversation completed with {message_count} messages!")
        print("🎯 Both agents reached a unanimous conclusion.")
    
    print("📄 Check conversations.json for the full conversation history.")
    
    return conversations

def main():
    """Main function to run the conversation orchestrator"""
    
    if len(sys.argv) > 1:
        # Topic provided as command line argument
        topic = " ".join(sys.argv[1:])
    else:
        # Interactive mode
        topic = input("Enter a topic for the agents to discuss until conclusion: ").strip()
    
    if not topic:
        print("❌ No topic provided. Please provide a topic for discussion.")
        return
    
    # Run the conversation cycle until conclusion
    run_conversation_until_conclusion(topic)

if __name__ == "__main__":
    main() 