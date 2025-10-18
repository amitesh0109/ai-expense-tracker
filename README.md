# 💰 AI Expense Tracker

An intelligent expense tracking application powered by AI agents. Simply tell it what you spent in natural language, and it handles the rest - categorization, storage, summaries, and multi-currency support.

## ✨ Features

- 🗣️ **Natural Language Input** - "I spent $45 on groceries" 
- 🤖 **AI-Powered Categorization** - Automatically categorizes expenses
- 💱 **Multi-Currency Support** - USD, EUR, GBP, INR, JPY, and more
- 📊 **Smart Summaries** - Monthly breakdowns by category
- 🗑️ **Easy Management** - Delete expenses with simple commands
- 💾 **Persistent Storage** - All data saved locally as JSON

## 🎥 Demo
```
You: I spent $45 on groceries at Whole Foods
🤖 ✅ Added $45 for food

You: Set currency to EUR
🤖 ✅ Currency set to EUR (€)

You: Show all expenses
🤖 💰 Total: €45.00

1. 2025-01-20: €45.00 - food (groceries at Whole Foods)

You: Monthly summary
🤖 📅 This Month: €45.00

  • Food: €45.00
```

## 🛠️ Tech Stack

- **AI Framework**: CrewAI for agent orchestration
- **LLM**: Google Gemini 2.0 Flash
- **Language**: Python 3.12
- **Tools**: Custom function calling with natural language understanding

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-expense-tracker.git
cd ai-expense-tracker
```

2. **Create virtual environment**
```bash
python3 -m venv myenv
source myenv/bin/activate  # On Windows: myenv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install crewai crewai-tools python-dotenv
```

4. **Set up environment variables**

Create a `.env` file:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your free Gemini API key at: https://aistudio.google.com/app/apikey

## 💻 Usage

**Run the tracker:**
```bash
python3 expense_tracker.py
```

**Available Commands:**
- Add expenses: `"I spent $45 on groceries"`
- View all: `"Show all expenses"` or `"List my expenses"`
- Monthly summary: `"Monthly summary"` or `"What did I spend this month?"`
- Delete: `"Delete expense 3"` (use numbers from the list)
- Change currency: `"Set currency to EUR"` (USD, EUR, GBP, INR, JPY, AUD, CAD, CNY)

## 📂 Project Structure
```
ai-expense-tracker/
├── expense_tracker.py    # Main application
├── expenses.json         # Expense data storage
├── settings.json         # Currency preferences
├── .env                  # API keys (not in git)
├── README.md            # This file
└── .gitignore           # Git ignore rules
```

## 🧠 How It Works

1. **Natural Language Processing**: User input is processed by Gemini LLM
2. **Intent Recognition**: AI agent determines which tool to use
3. **Tool Execution**: CrewAI executes the appropriate function
4. **Data Management**: Expenses stored in JSON with persistent settings
5. **Response Generation**: AI formats and returns human-friendly response

## 🎯 Key Learning Outcomes

This project demonstrates:
- AI agent development with CrewAI
- LLM integration (Gemini API)
- Custom tool/function creation
- Natural language understanding
- CRUD operations with file-based storage
- Multi-currency data handling
- Production error handling

## 🔮 Future Enhancements

- [ ] Budget alerts and notifications
- [ ] Data visualization (charts/graphs)
- [ ] Export to CSV/Excel
- [ ] Recurring expense tracking
- [ ] Multiple user support
- [ ] Web interface
- [ ] Database integration (PostgreSQL)
- [ ] Receipt photo upload and OCR

## 🤝 Contributing

Feel free to fork this project and submit pull requests!

## 📄 License

MIT License - feel free to use this for your own projects!

## 👨‍💻 Author

**[Your Name]**
- Building AI agents for practical applications
- Learning: AI/ML, LLMs, Agent Frameworks
- Goal: Transitioning to AI Engineering role

## 🙏 Acknowledgments

- Built with [CrewAI](https://www.crewai.com/)
- Powered by [Google Gemini](https://ai.google.dev/)
- Inspired by the need for smarter personal finance tools

---

⭐ Star this repo if you found it helpful!