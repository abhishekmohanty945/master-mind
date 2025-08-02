#!/usr/bin/env python3
"""
Sunny Contribution Script - Automatically contributes to ongoing discussions
"""

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))

from agent import SunnyAgent

def main():
    """Main function to contribute to ongoing discussions"""
    agent = SunnyAgent()
    
    print("☀️  Sunny Agent - Contributing to Discussion")
    print("=" * 50)
    
    # Contribute to the latest conversation
    result = agent.contribute_to_discussion()
    
    if result:
        print(f"✅ Successfully contributed to the discussion!")
    else:
        print("ℹ️  No recent conversations to respond to")

if __name__ == "__main__":
    main() 