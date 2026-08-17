#!/usr/bin/env python3
"""
LoansJagat AI Assessment System - Setup Verification Script
Run this to verify everything is set up correctly before starting the app
"""

import os
import sys
from pathlib import Path

def print_header(text):
    """Print a formatted header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def print_status(item, status, detail=""):
    """Print item status"""
    symbol = "✅" if status else "❌"
    print(f"{symbol} {item:<40} {detail}")

def check_python_version():
    """Check Python version"""
    print_header("1. Python Version Check")
    version = sys.version_info
    required = (3, 8)
    is_valid = version >= required
    
    print_status(
        "Python Version",
        is_valid,
        f"({version.major}.{version.minor}.{version.micro})"
    )
    return is_valid

def check_env_file():
    """Check if .env file exists"""
    print_header("2. Environment Configuration")
    env_path = Path(".env")
    exists = env_path.exists()
    
    print_status(".env file exists", exists)
    
    if exists:
        with open(env_path) as f:
            content = f.read()
            has_key = "GEMINI_API_KEY" in content
            print_status("GEMINI_API_KEY configured", has_key)
            return has_key
    
    return False

def check_requirements():
    """Check if requirements.txt exists"""
    print_header("3. Dependencies Check")
    req_path = Path("requirements.txt")
    exists = req_path.exists()
    
    print_status("requirements.txt exists", exists)
    
    if exists:
        packages = []
        with open(req_path) as f:
            packages = [line.strip() for line in f if line.strip() and not line.startswith("#")]
        
        print(f"\n  Required packages ({len(packages)}):")
        for pkg in packages:
            print(f"    • {pkg}")
        
        return len(packages) > 0
    
    return False

def check_installed_packages():
    """Check if required packages are installed"""
    print_header("4. Installed Packages Check")
    
    required = [
        "streamlit",
        "google.generativeai",
        "dotenv",
        "plotly",
        "pandas",
        "numpy"
    ]
    
    all_installed = True
    for package in required:
        try:
            __import__(package)
            print_status(f"  {package}", True)
        except ImportError:
            print_status(f"  {package}", False, "(Not installed)")
            all_installed = False
    
    return all_installed

def check_app_file():
    """Check if app.py exists and is valid"""
    print_header("5. Application File Check")
    
    app_path = Path("app.py")
    exists = app_path.exists()
    
    print_status("app.py exists", exists)
    
    if exists:
        size = app_path.stat().st_size
        print_status("app.py file size", True, f"({size:,} bytes)")
        
        # Check for key content
        with open(app_path) as f:
            content = f.read()
            has_streamlit = "import streamlit" in content
            has_gemini = "google.generativeai" in content
            has_plotly = "plotly" in content
            
            print_status("Contains Streamlit", has_streamlit)
            print_status("Contains Google Gemini", has_gemini)
            print_status("Contains Plotly charts", has_plotly)
            
            return all([has_streamlit, has_gemini, has_plotly])
    
    return False

def check_documentation():
    """Check if documentation files exist"""
    print_header("6. Documentation Files")
    
    docs = {
        "README.md": "Full documentation",
        "QUICKSTART.md": "Quick start guide",
        "CHARTS_GUIDE.md": "Charts explanation",
        "IMPROVEMENTS.md": "What's new",
        "PROJECT_SUMMARY.md": "Project summary"
    }
    
    all_exist = True
    for file, description in docs.items():
        exists = Path(file).exists()
        print_status(f"  {file}", exists, description)
        all_exist = all_exist and exists
    
    return all_exist

def print_summary(results):
    """Print verification summary"""
    print_header("Verification Summary")
    
    all_passed = all(results.values())
    status = "✅ ALL CHECKS PASSED!" if all_passed else "⚠️  SOME CHECKS FAILED"
    
    print(f"Status: {status}\n")
    
    for check, result in results.items():
        symbol = "✅" if result else "❌"
        print(f"  {symbol} {check}")
    
    return all_passed

def print_next_steps(all_passed):
    """Print next steps"""
    print_header("Next Steps")
    
    if all_passed:
        print("""
✅ Everything is ready! You can now start the application:

    streamlit run app.py

The app will open automatically in your browser at:
    http://localhost:8501

Then follow these steps:
  1. Enter your loan details
  2. Click "🔍 FULL AI ANALYSIS"
  3. Wait for the AI analysis (10-30 seconds)
  4. Review the beautiful charts and analysis
  5. Check all 13 sections for insights
        """)
    else:
        print("""
⚠️  Please fix the failed checks before running the app:

1. Install missing packages:
   pip install -r requirements.txt

2. Create/update .env file with your API key:
   GEMINI_API_KEY=your_key_here

3. Verify all files are in place

Then run the verification script again.
        """)

def main():
    """Main verification function"""
    print("\n" + "="*60)
    print("  LoansJagat AI Assessment System - Setup Verification")
    print("="*60)
    
    results = {
        "Python Version": check_python_version(),
        "Environment Config": check_env_file(),
        "Requirements File": check_requirements(),
        "Application File": check_app_file(),
        "Documentation": check_documentation(),
    }
    
    # Try to check installed packages
    try:
        results["Installed Packages"] = check_installed_packages()
    except Exception as e:
        print_header("4. Installed Packages Check")
        print(f"⚠️  Could not verify: {str(e)}")
        print("   Run: pip install -r requirements.txt")
        results["Installed Packages"] = False
    
    all_passed = print_summary(results)
    print_next_steps(all_passed)
    
    # Return exit code
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
