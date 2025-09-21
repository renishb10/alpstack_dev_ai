# Alpstack Dev AI (Engineering Team)

Welcome to **Alpstack Dev AI**, an **AI-powered Engineering Team** built on [crewAI](https://crewai.com).  
This project simulates a **complete software engineering workflow** using a crew of specialized AI agents, from **requirements → design → implementation → frontend → testing**.

The system is designed to help **prototype software projects end-to-end** quickly and can scale into larger engineering organizations.

---

## 🚀 What Alpstack Dev Does

Alpstack Dev AI represents a **virtual engineering team** with distinct roles:

- **Engineering Lead**

  - Reads the requirements and produces a **detailed software design**.
  - Defines the module, class, and method signatures.

- **Backend Engineer**

  - Implements the design into a **working Python module**.
  - Ensures code is self-contained and testable.

- **Frontend Engineer**

  - Builds a simple **Gradio-based UI** to demonstrate the backend.
  - Provides a prototype to showcase functionality.

- **Test Engineer**
  - Writes **unit tests** for the backend module.
  - Ensures correctness and prevents regressions.

---

## 🧩 Workflow

The **crew** executes tasks in a **sequential process**:

1. **Design Task** → Engineering Lead creates design (`output/{module_name}_design.md`)
2. **Code Task** → Backend Engineer writes backend (`output/{module_name}`)
3. **Frontend Task** → Frontend Engineer creates demo UI (`output/app.py`)
4. **Test Task** → Test Engineer writes unit tests (`output/test_{module_name}`)

This simulates a **real-world engineering pipeline**, automated with AI.

---

## ⚙️ Installation

### Requirements

- Python **>=3.10, <3.14**
- [UV](https://docs.astral.sh/uv/) (for dependency management)
- An **OpenAI API key** in a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

### Setup

```bash
pip install uv
uv sync
```

---

## ▶️ Running the Crew

To run Alpstack Dev AI:

```bash
crewai run
```

This will:

- Generate a **design document**
- Produce a **Python backend**
- Build a **Gradio prototype UI**
- Create a **unit test suite**

Outputs will be saved to the `output/` directory.

---

## 📝 Example Run (Monthly Budget App)

**Requirements Input:**

```
A simple monthly budget app.
The system should allow users to:
- Create a monthly budget with income and expenses
- Add, edit, and remove expense categories
- Track total expenses vs budgeted income
- Report remaining balance at any point
- Prevent overspending beyond budget
```

**Expected Outputs:**

- `output/budget.py` → Backend module implementing `Budget` class
- `output/budget_design.md` → Design document
- `output/app.py` → Gradio demo UI
- `output/test_budget.py` → Unit tests

---

## 📈 Scaling Alpstack Dev

This crew is designed as a **scalable engineering framework**:

- 🔹 **Add new roles** → e.g., _DevOps Engineer, Product Manager, Security Auditor_
- 🔹 **Extend workflows** → parallel processes, hierarchical management, CI/CD integration
- 🔹 **Persistent memory** → store design choices, coding conventions, test history
- 🔹 **Multi-project mode** → run multiple engineering teams in parallel
- 🔹 **Tool integration** → link with GitHub, Jira, CI pipelines for real-world use

Over time, this can evolve into a **full AI-powered software factory**.

---

## 📂 Project Structure

```
.
├── config/
│   ├── agents.yaml       # Agent definitions
│   ├── tasks.yaml        # Task definitions
├── src/
│   └── alpstack_dev_ai/
│       └── crew.py       # Crew setup
├── output/               # Generated outputs (design, code, UI, tests)
├── .env                  # API keys
├── README.md
```

---

## 📚 Resources

- [crewAI Docs](https://docs.crewai.com)
- [Gradio](https://gradio.app)
- [UV package manager](https://docs.astral.sh/uv/)

---

✨ With Alpstack Dev AI, you now have a **scalable AI engineering team** at your fingertips — ready to **design, build, test, and demo software** automatically.
