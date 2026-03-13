# 🎯 Vision Board AI Agent

An intelligent web application that transforms vision board goals into actionable plans using AI-powered roadmaps, progress tracking, and personalized coaching.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![Claude AI](https://img.shields.io/badge/AI-Claude%20Sonnet%204-purple.svg)

## 📸 Features

- **🗺️ AI-Powered Roadmaps**: Generate personalized, step-by-step action plans for each goal using Claude AI
- **📊 Progress Tracking**: Visual progress bars, status updates, and comprehensive goal management
- **📝 Goal Journal**: Document your journey with text entries and photo uploads
- **💬 AI Coach**: Interactive chat for motivation, guidance, and strategy
- **⚡ Motivational Boosts**: Get personalized encouragement tailored to your progress
- **🎨 Beautiful UI**: Custom green color palette with responsive, mobile-friendly design

## 🛠️ Tech Stack

**Backend:**
- Python 3.8+
- Flask (Web Framework)
- Anthropic Claude API (Sonnet 4)

**Frontend:**
- HTML5, CSS3, JavaScript
- Responsive design (mobile & desktop)

**Data Storage:**
- JSON file-based database
- Browser LocalStorage for journal entries

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Anthropic API Key ([Get one here](https://console.anthropic.com/))

### Installation

1. **Clone the repository**
```bash
   git clone https://github.com/aparnabiju09/vision-board-ai-agent.git
   cd vision-board-ai-agent
```

2. **Install dependencies**
```bash
   pip install -r requirements.txt
```

3. **Set up environment variables**
   
   Create a `.env` file in the root directory:
```
   ANTHROPIC_API_KEY=your_api_key_here
```

4. **Run the application**
```bash
   python app.py
```

5. **Open your browser**
   
   Navigate to `http://localhost:5000`

## 📖 Usage

1. **View Goals**: See all your vision board goals organized by category
2. **Generate Roadmap**: Click on any goal to get an AI-generated action plan
3. **Track Progress**: Update your progress with accomplishments and percentage increases
4. **Journal**: Document your journey with text and photos
5. **Chat with AI**: Get personalized advice and motivation anytime
6. **Get Motivated**: Receive instant motivational boosts for specific goals

## 🎯 Use Case

This application was built to help manage and achieve multiple long-term goals across different life areas:

- 🎵 **Music & Concerts**: Tracking concert attendance and musical skill development
- ✈️ **Travel & Adventure**: Planning trips and relocations
- 📱 **Content & Journalism**: Building creative skills and career development
- 🎓 **Education & Career**: CS engineering and professional growth
- 🚗 **Transportation Skills**: License acquisition and driving skills
- 💰 **Finance & Personal Growth**: Investment and continuous learning

## 🔐 Security Notes

- Never commit your `.env` file or API keys to GitHub
- The `.gitignore` file is configured to protect sensitive information
- All API calls are server-side to protect your API key

## 📁 Project Structure
```
vision-board-ai-agent/
├── app.py                 # Flask web server & API routes
├── database.py           # JSON database management
├── ai_agent.py          # Claude AI integration
├── main.py              # CLI interface (optional)
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (not in repo)
├── .gitignore          # Git ignore rules
├── templates/
│   ├── index.html      # Main dashboard
│   └── chat.html       # Chat interface
├── static/
│   └── style.css       # Styling
└── data/
    └── goals.json      # Goal storage (auto-created)
```

## 🌟 Key Features Explained

### AI-Powered Roadmap Generation

The app uses Claude Sonnet 4 to analyze each goal and generate:
- 6-8 specific, actionable steps
- Realistic timelines
- Immediate next actions
- Motivational messaging

### Goal Journal with Photos

Users can:
- Write detailed entries about their progress
- Upload multiple photos per entry
- View chronological history
- Click photos to view full-size

### Intelligent Progress Tracking

- Visual progress bars
- Status badges (Not Started, In Progress, Completed)
- Priority levels (High, Medium, Low)
- Category organization
- Automatic stats dashboard

## 🔮 Future Enhancements

- [ ] Email/SMS notifications for reminders
- [ ] Calendar integration for deadlines
- [ ] Real-time concert/event API integration
- [ ] Multi-user support with authentication
- [ ] Data export (PDF reports)
- [ ] Mobile app version
- [ ] Integration with productivity tools (Notion, Trello)

## 📝 License

This project is open source and available for educational purposes.

## 👤 Author

**Aparna Biju**

- GitHub: [@aparnabiju09](https://github.com/aparnabiju09)
- Project Link: [Vision Board AI Agent](https://github.com/aparnabiju09/vision-board-ai-agent)

## 🙏 Acknowledgments

- Built with [Anthropic Claude AI](https://www.anthropic.com/)
- Inspired by the need for intelligent goal management
- Designed for anyone working toward multiple ambitious life goals

---

⭐ If you find this project helpful, please consider giving it a star!