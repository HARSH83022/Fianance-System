#!/usr/bin/env python3
"""
Test script to verify Google Gemini API key is working
"""

import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

print("=" * 60)
print("  LoansJagat - Google Gemini API Test")
print("=" * 60)

# Load environment
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("\n❌ ERROR: GEMINI_API_KEY not found in .env file")
    print("\nFix: Create/update .env file with:")
    print('   GEMINI_API_KEY=your_api_key_here')
    sys.exit(1)

print(f"\n✅ API Key found: {api_key[:20]}...")

# Try to configure
try:
    genai.configure(api_key=api_key)
    print("✅ API Key configured successfully")
except Exception as e:
    print(f"❌ Configuration failed: {str(e)}")
    sys.exit(1)

# Try a simple request
print("\n🔄 Testing API call...")
try:
    model = genai.GenerativeModel("gemini-3.6-flash")
    response = model.generate_content(
        "Return JSON: {\"test\": \"success\"}",
        generation_config=genai.types.GenerationConfig(
            temperature=0.1,
            max_output_tokens=100
        )
    )
    
    # Handle multi-part response
    try:
        result_text = response.text
    except ValueError:
        result_text = ""
        if response.parts:
            for part in response.parts:
                if hasattr(part, 'text'):
                    result_text += part.text
    
    print(f"✅ API Response received: {result_text[:100]}")
    print("\n" + "=" * 60)
    print("✅ API IS WORKING!")
    print("=" * 60)
    print("\nYou can now run: streamlit run app.py")
    
except Exception as e:
    print(f"❌ API Call failed: {str(e)}")
    print(f"\nError type: {type(e).__name__}")
    print("\n⚠️  Possible issues:")
    print("   1. API key is invalid or expired")
    print("   2. API key has been disabled")
    print("   3. Project quota exceeded")
    print("   4. Internet connection issue")
    print("\n🔧 Solutions:")
    print("   - Get a new API key from: https://aistudio.google.com/app/apikey")
    print("   - Check your internet connection")
    print("   - Check API quotas at: https://console.cloud.google.com")
    sys.exit(1)
