# 🤖 Multi-Agent Customer Support Application

A Multi-Agent AI Customer Support application built using **Microsoft AutoGen**, **OpenAI GPT**, and **Streamlit**.

The application automatically detects a user's intent, routes the request to the appropriate department using a Routing Agent, and responds using the department's dedicated knowledge base.

---

## 📌 Project Overview

This application simulates an enterprise customer support portal for a company selling electronic gadgets.

Instead of using a single AI assistant, the system uses multiple specialized AI agents.

The Routing Agent analyzes the user's question and forwards it to the correct department agent.

Each department agent answers only from its own knowledge base.

---

## 🚀 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.11+ | Programming Language |
| Microsoft AutoGen | Multi-Agent Framework |
| OpenAI GPT-4.1 Mini | Large Language Model |
| Streamlit | Web User Interface |
| python-dotenv | Environment Variable Management |
| JSON | Department Knowledge Base |
| Git | Version Control |
| GitHub | Source Code Repository |

---

## 📦 Python Packages

```text
streamlit
autogen-agentchat
autogen-ext[openai]
python-dotenv
```

Install using:

```bash
pip install -r requirements.txt
```

---

# 🏗 Project Structure

```text
Autogen_Customer_Support/
│
├── knowledge/
│   ├── it.json
│   ├── admin.json
│   ├── hr.json
│   ├── accounts.json
│   └── compliance.json
│
├── app.py
├── agents.py
├── utils.py
├── styles.css
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

# 🤖 Multi-Agent Architecture

```text
                    User
                      │
                      ▼
          Routing Agent (AutoGen)
                      │
      ┌───────────────┼────────────────┐
      │               │                │
      ▼               ▼                ▼
 IT Manager      HR Manager      Admin Manager
      │
      ▼
IT Knowledge Base

Accounts Manager
      │
      ▼
Accounts Knowledge Base

Compliance Manager
      │
      ▼
Compliance Knowledge Base
```

---

# 🔄 Application Flow

```text
User Question
      │
      ▼
Routing Agent
      │
      ▼
Department Detection
      │
      ▼
Load Department JSON
      │
      ▼
Department Agent
      │
      ▼
Response to User
```

---

# 🧠 Department Agents

The application contains six AI agents.

### Routing Agent

Responsible for:

- Detecting user intent
- Selecting the correct department

---

### IT Manager

Handles:

- Password reset
- VPN issues
- Outlook issues
- Laptop performance
- Printer issues
- Microsoft Office installation

---

### Admin Manager

Handles:

- Meeting room booking
- Office timings
- Parking
- Guest pass
- Cafeteria
- Transport

---

### HR Manager

Handles:

- Leave policy
- Work From Home
- Holiday calendar
- Insurance
- Salary revision
- Maternity leave

---

### Accounts Manager

Handles:

- Expense reimbursement
- Vendor payment
- Salary credit
- Travel claim
- Invoice submission
- Tax deduction

---

### Compliance Manager

Handles:

- Information Security
- Data Privacy
- NDA
- Code of Conduct
- ISO Policy
- Security Awareness

---

# 📂 Knowledge Base

Each department maintains its own JSON knowledge base.

Example:

```text
knowledge/
│
├── it.json
├── admin.json
├── hr.json
├── accounts.json
└── compliance.json
```

Each department agent can answer only from its own JSON file.

---

# 🖥 Streamlit Features

- Enterprise Dashboard
- Professional UI
- AI Assistant Panel
- Active Department
- Active Agent
- Chat History
- Clear Chat
- Responsive Layout

---

# ⚙ Configuration

Create a `.env` file.

```env
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4.1-mini
```

---

# ▶ Running the Application

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Run Streamlit

```bash
streamlit run app.py
```

---

# 💬 Sample Questions

## IT

- How do I reset my password?
- VPN is not working.
- Outlook is not opening.

## HR

- Leave policy?
- Holiday calendar?
- Work from home policy?

## Admin

- Office timings?
- Parking facility?
- Meeting room booking?

## Accounts

- Salary credit date?
- Vendor payment status?
- Expense reimbursement?

## Compliance

- Data Privacy Policy?
- NDA Policy?
- Code of Conduct?

---

# 🎯 Key Features

- Multi-Agent Architecture
- Intelligent Routing Agent
- Department-wise AI Agents
- Department-specific Knowledge Base
- Automatic Department Detection
- Enterprise Dashboard UI
- Modular Code Structure
- Easy to Extend
- Simple Project Structure

---

# 🔮 Future Enhancements

- Database Integration
- RAG-based Knowledge Base
- PDF Knowledge Base
- Azure OpenAI Support
- Authentication
- Conversation Memory
- Agent Analytics Dashboard
- Ticket Generation
- Email Notifications

---

# 👩‍💻 Author

**Sheela Senthil**

Built using:

- Microsoft AutoGen
- OpenAI GPT
- Streamlit
- Python

---

# ⭐ If you found this project useful

Please consider giving this repository a ⭐ on GitHub.