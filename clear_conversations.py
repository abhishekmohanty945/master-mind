#!/usr/bin/env python3
"""
Clear Conversations Utility - Clears the conversations.json file
"""

import json
import os
from pathlib import Path
from datetime import datetime

def backup_conversations():
    """Create a backup of the current conversations"""
    conversations_file = Path("conversations.json")
    if conversations_file.exists():
        try:
            with open(conversations_file, 'r', encoding='utf-8') as f:
                conversations = json.load(f)
            
            if conversations:
                # Create backup filename with timestamp
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                backup_file = Path(f"conversations_backup_{timestamp}.json")
                
                with open(backup_file, 'w', encoding='utf-8') as f:
                    json.dump(conversations, f, indent=2, ensure_ascii=False)
                
                print(f"✅ Backup created: {backup_file}")
                return backup_file
            else:
                print("ℹ️  No conversations to backup (file is empty)")
                return None
        except Exception as e:
            print(f"❌ Error creating backup: {e}")
            return None
    else:
        print("ℹ️  No conversations.json file found")
        return None

def clear_conversations(force=False):
    """Clear the conversations.json file"""
    conversations_file = Path("conversations.json")
    
    if not conversations_file.exists():
        print("ℹ️  conversations.json file does not exist")
        return True
    
    # Load current conversations to show count
    try:
        with open(conversations_file, 'r', encoding='utf-8') as f:
            conversations = json.load(f)
        conversation_count = len(conversations)
    except Exception as e:
        print(f"❌ Error reading conversations: {e}")
        return False
    
    if conversation_count == 0:
        print("ℹ️  conversations.json is already empty")
        return True
    
    if not force:
        print(f"📊 Current conversations: {conversation_count} messages")
        print("⚠️  This will permanently delete all conversations!")
        
        # Ask for confirmation
        response = input("Are you sure you want to clear all conversations? (yes/no): ").strip().lower()
        if response not in ['yes', 'y']:
            print("❌ Operation cancelled")
            return False
    
    # Create backup before clearing
    backup_file = backup_conversations()
    
    # Clear the file
    try:
        with open(conversations_file, 'w', encoding='utf-8') as f:
            json.dump([], f, indent=2, ensure_ascii=False)
        
        print(f"✅ Successfully cleared {conversation_count} conversations")
        if backup_file:
            print(f"💾 Backup saved as: {backup_file}")
        return True
        
    except Exception as e:
        print(f"❌ Error clearing conversations: {e}")
        return False

def show_conversation_stats():
    """Show statistics about current conversations"""
    conversations_file = Path("conversations.json")
    
    if not conversations_file.exists():
        print("ℹ️  conversations.json file does not exist")
        return
    
    try:
        with open(conversations_file, 'r', encoding='utf-8') as f:
            conversations = json.load(f)
        
        if not conversations:
            print("ℹ️  No conversations found")
            return
        
        print(f"📊 Conversation Statistics:")
        print(f"   Total messages: {len(conversations)}")
        
        # Count by agent
        agent_counts = {}
        for conv in conversations:
            agent = conv.get("agent", "unknown")
            agent_counts[agent] = agent_counts.get(agent, 0) + 1
        
        print(f"   By agent:")
        for agent, count in agent_counts.items():
            emoji = "🤖" if agent == "abhishek" else "☀️" if agent == "sunny" else "👤"
            print(f"     {emoji} {agent}: {count} messages")
        
        # Show latest conversation
        latest = conversations[-1]
        print(f"   Latest message: {latest.get('agent', 'unknown')} - {latest.get('thought', '')[:50]}...")
        
    except Exception as e:
        print(f"❌ Error reading conversations: {e}")

def main():
    """Main function"""
    import sys
    
    print("🧹 Clear Conversations Utility")
    print("=" * 40)
    
    # Parse command line arguments
    force = "--force" in sys.argv
    show_stats = "--stats" in sys.argv or "-s" in sys.argv
    help_requested = "--help" in sys.argv or "-h" in sys.argv
    
    if help_requested:
        print("""
Usage: python clear_conversations.py [options]

Options:
  --force, -f    Clear without confirmation
  --stats, -s    Show conversation statistics
  --help, -h     Show this help message

Examples:
  python clear_conversations.py              # Clear with confirmation
  python clear_conversations.py --force      # Clear without confirmation
  python clear_conversations.py --stats      # Show statistics only
  python clear_conversations.py -s           # Show statistics only
        """)
        return
    
    if show_stats:
        show_conversation_stats()
        return
    
    # Clear conversations
    success = clear_conversations(force=force)
    
    if success:
        print("\n✅ Conversations cleared successfully!")
        print("💡 You can now start fresh conversations with:")
        print("   python conversation_orchestrator.py 'Your topic here'")
    else:
        print("\n❌ Failed to clear conversations")

if __name__ == "__main__":
    main() 