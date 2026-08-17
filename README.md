# 🏦 LoansJagat AI Assessment System

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-url.streamlit.app)

An advanced AI-powered loan eligibility and assessment platform built with **Streamlit** and **Google Gemini AI**.

## ✨ Features

### 🎨 Beautiful Modern UI
- Professional gradient design (purple-blue theme)
- Interactive cards with smooth animations
- Color-coded status indicators (Green/Yellow/Red)
- Fully responsive layout (Desktop, Tablet, Mobile)

### 📊 7 Interactive Charts & Visualizations
- **Risk Gauge Chart** - Visual risk assessment (0-10)
- **Approval Probability Pie Chart** - Success likelihood
- **EMI Budget Analysis Chart** - Income allocation breakdown
- **Interest Rate Comparison Chart** - Bank rates comparison
- **EMI Amount Comparison Chart** - Monthly payment analysis
- **Process Optimization Chart** - Traditional vs AI time comparison
- **Daily Capacity Chart** - Business capacity improvement

### 🤖 Complete AI Analysis (13 Sections)
1. **Applicant Analysis** - Eligibility status, risk score, approval probability
2. **Financial Analysis** - Income, EMI ratio, disposable capacity
3. **Interest Rates** - Suggested rates and affecting factors
4. **Document Verification** - Required documents and status
5. **Fraud Detection** - Fraud score and suspicious indicators
6. **Bank Recommendations** - Top 3 banks with detailed comparison
7. **Strengths** - Your positive factors
8. **Weaknesses** - Areas for improvement
9. **Red Flags** - Risk indicators
10. **Action Plan** - Actionable recommendations
11. **AI Process Optimization** - Time & cost savings
12. **Business Impact** - LoansJagat metrics
13. **Detailed Analysis** - Hindi-English report

## 🚀 Quick Start

### Deploy on Streamlit Cloud (Recommended)

1. **Fork this repository** on GitHub
2. **Go to** [Streamlit Cloud](https://share.streamlit.io)
3. **Click** "New app"
4. **Connect** your GitHub repo
5. **Select** `app.py` as main file
6. **Add Secret:** Go to Settings → Secrets and add:
   ```
   GEMINI_API_KEY = your_api_key_here
   ```
7. **Deploy!** 🎉

### Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/HARSH83022/Finance-System.git
cd Finance-System

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create .env file
echo GEMINI_API_KEY=your_api_key_here > .env

# 4. Run the app
streamlit run app.py
```

## 🔐 Getting Your API Key

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the key
4. Add to `.env` file or Streamlit Secrets

## 📋 Input Fields

- **Full Name** - Your name
- **Age** - Between 18-75
- **Employment Type** - Salaried, Self-Employed, Business, Freelancer, Retired
- **Monthly Income** - In rupees (₹)
- **Credit Score** - Between 300-900
- **Years Employed** - Employment history
- **Existing EMI** - Current loan obligations
- **Loan Amount** - Required loan amount
- **Tenure** - Loan period (12, 24, 36, 48, 60 months)

## 📊 Output Analysis

Each analysis includes:
- ✅ Status badge (Eligible/Not Eligible/Conditional)
- 📊 Risk score gauge (0-10)
- 🎯 Approval probability
- 💰 Financial health metrics
- 🏦 Bank recommendations with charts
- 📈 Comparison visualizations
- ✓ Strengths & ⚠️ Weaknesses
- 🚩 Red flags assessment
- 💡 Actionable recommendations
- 📖 Detailed analysis report

## 🛠️ Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| Frontend | Streamlit | 1.41.1 |
| AI Engine | Google Gemini | 3.6 Flash |
| Charts | Plotly | 5.24.1 |
| Data Processing | Pandas + NumPy | Latest |
| Configuration | Python-dotenv | 1.0.1 |
| Language | Python | 3.8+ |

## 📁 Project Structure

```
LoansJagat/
├── app.py                      # Main application
├── requirements.txt            # Dependencies
├── .env                        # API configuration (not in repo)
├── .gitignore                  # Git ignore rules
├── .streamlit/
│   └── config.toml            # Streamlit configuration
├── README.md                   # This file
├── GETTING_STARTED.md         # Setup guide
├── QUICKSTART.md              # Quick reference
├── CHARTS_GUIDE.md            # Chart explanations
├── IMPROVEMENTS.md            # Features overview
├── PROJECT_SUMMARY.md         # Project details
├── verify_setup.py            # Setup verification script
└── test_api.py                # API testing script
```

## 🎨 UI Design

### Color Palette
- **Primary:** #667eea (Purple Blue)
- **Secondary:** #764ba2 (Deep Purple)
- **Success:** #28a745 (Green)
- **Warning:** #ffc107 (Amber)
- **Danger:** #dc3545 (Red)

### Key Features
- Gradient backgrounds
- Smooth animations
- Responsive cards
- Interactive charts
- Professional typography

## 📈 Example Usage

### Step 1: Enter Details
Fill in your loan application details in the input form.

### Step 2: Click Analyze
Click "🔍 FULL AI ANALYSIS" button to start.

### Step 3: Review Results
- Check your approval status
- Review all 13 analysis sections
- Study the charts and recommendations
- Follow the action plan

### Step 4: Choose Bank
Select from recommended banks with best rates.

## 🔧 Configuration

### Streamlit Secrets (for Cloud Deployment)
In Streamlit Cloud dashboard, add under Settings → Secrets:
```toml
GEMINI_API_KEY = "your_api_key_here"
```

### Local Environment (.env)
```
GEMINI_API_KEY=your_api_key_here
```

## 📊 Performance

- **Response Time:** 10-30 seconds
- **Charts:** Instant rendering
- **API Calls:** 1 per analysis
- **Data Storage:** None (stateless)
- **Memory Usage:** ~100MB
- **Supported Users:** Unlimited (with API quota)

## 🆘 Troubleshooting

### API Key Not Working
```bash
python test_api.py
```

### Setup Verification
```bash
python verify_setup.py
```

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Clear Cache
```bash
streamlit cache clear
```

## 📞 Support & Documentation

- 📖 **GETTING_STARTED.md** - Complete setup guide
- 📖 **QUICKSTART.md** - Quick reference
- 📖 **CHARTS_GUIDE.md** - Understanding charts
- 📖 **IMPROVEMENTS.md** - Features overview
- 📖 **PROJECT_SUMMARY.md** - Project details

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is proprietary to LoansJagat.

## 🙋 Questions?

- Check the documentation files in the repo
- Run `python test_api.py` to verify setup
- Review error messages carefully

---

## 🎉 Ready to Use!

Your AI-powered loan assessment system is ready to transform lending.

**[Deploy on Streamlit Cloud](https://share.streamlit.io)** | **[View Documentation](./GETTING_STARTED.md)**

---

**Made with ❤️ using Streamlit + Google Gemini + Plotly**

```
🏦 LoansJagat AI
📊 Beautiful • Smart • Fast
🚀 Empowering Loan Decisions
```

*Last Updated: 2024*
*Version: 1.0 - Production Ready*
