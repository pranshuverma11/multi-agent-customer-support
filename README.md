# 🤖 Multi-Agent Customer Support System

An AI-powered customer support chatbot built using **FastAPI**, **Groq Llama 3.3**, and a **Multi-Agent Architecture**. The system intelligently routes user queries to specialized AI agents such as FAQ, Billing, Shipping, and Technical Support.

---

# 📌 Project Overview

Traditional customer support systems often use a single chatbot for every type of query, which can reduce response quality.

This project solves that problem by using a **Router Agent** that classifies the user's question and forwards it to the most appropriate specialized AI agent.

Each agent is responsible for answering a specific category of customer queries, making the responses more accurate and organized.

---

# 🚀 Features

- 🤖 AI-powered customer support chatbot
- 🧠 Multi-Agent Architecture
- 📌 Intelligent Router Agent
- 📚 FAQ Knowledge Base
- 💳 Billing Support Agent
- 🚚 Shipping Support Agent
- 🛠 Technical Support Agent
- 💬 Chat History
- 🧹 Clear Chat Option
- 🎨 Modern Responsive User Interface
- ⚡ FastAPI Backend
- 🦙 Groq Llama 3.3 Integration

---

# 🏗️ System Architecture

```
                User
                  │
                  ▼
        FastAPI Web Application
                  │
                  ▼
            Router Agent
                  │
     ┌────────────┼────────────┐
     │            │            │
     ▼            ▼            ▼
 FAQ Agent   Billing Agent  Shipping Agent
                  │
                  ▼
          Technical Agent
                  │
                  ▼
          Groq Llama 3.3 API
                  │
                  ▼
              AI Response
```

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| FastAPI | Backend Framework |
| Groq API | AI Model Access |
| Llama 3.3 | Large Language Model |
| HTML | Frontend Structure |
| CSS | User Interface |
| JavaScript | Frontend Interaction |
| Jinja2 | HTML Templates |
| Git | Version Control |
| GitHub | Project Hosting |

---

# 📂 Project Structure

```
Multi-Agent Customer Support System/

│

├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── router_agent.py
│   │   │   ├── faq_agent.py
│   │   │   ├── billing_agent.py
│   │   │   ├── shipping_agent.py
│   │   │   └── technical_agent.py
│   │   │
│   │   ├── services/
│   │   ├── static/
│   │   ├── templates/
│   │   └── main.py
│   │
│   ├── knowledge_base/
│   │   └── company_faq.txt
│   │
│   ├── .env
│   ├── requirements.txt
│   └── .gitignore
│
├── screenshots/
│
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone <repository-url>
```

## Open Project

```bash
cd backend
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

Windows

```bash
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Add Groq API Key

Create a `.env` file.

```
GROQ_API_KEY=your_api_key_here
```

## Run the Application

```bash
python -m uvicorn app.main:app --reload
```

Open your browser:

```
http://127.0.0.1:8000
```

---

# 💬 Sample Queries

### FAQ

- What is your refund policy?
- What are your working hours?

### Billing

- I was charged twice.
- I need my invoice.

### Shipping

- Do you provide international shipping?
- Where is my order?

### Technical

- My application crashes.
- Login is not working.

---

# 📷 Screenshots

Add screenshots inside the `screenshots` folder.

Example:

```
screenshots/
│
├── homepage.png
├── faq.png
├── billing.png
├── shipping.png
├── technical.png
└── chat-history.png
```

---

# 🔮 Future Improvements

- User Authentication
- Database Integration
- Conversation Memory
- Voice Assistant Support
- Sentiment Analysis
- Admin Dashboard
- Analytics Dashboard
- Email Notifications
- Multi-language Support

---

# 🎯 Learning Outcomes

This project demonstrates:

- Multi-Agent AI Architecture
- API Integration
- Prompt Engineering
- FastAPI Development
- Frontend Integration
- Backend Development
- Software Architecture
- AI-based Customer Support

---

# 👨‍💻 Author

**Pranshu Verma**

B.Tech Project

Multi-Agent Customer Support System

---

# 📄 License

This project is developed for educational purposes.