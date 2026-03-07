# 🚀 C++ Log Analysis Agent (ReAct-Based, Tool-Orchestrated)

A structured **Agentic AI system** that analyzes C++ crash logs using a deterministic tool layer combined with an LLM-powered reasoning loop.

This project demonstrates how to build a **production-style AI agent backend** without relying on heavy frameworks — using strict JSON contracts, controlled tool orchestration, and defensive parsing.

---

## 🔥 Overview

This agent:

* Detects C++ runtime failures from logs
* Classifies error types
* Suggests probable root causes
* Recommends structured debugging steps
* Uses a multi-step ReAct reasoning loop

Unlike simple prompt-based systems, this agent uses:

* ✅ Strict JSON tool calling
* ✅ Deterministic backend tools
* ✅ Controlled reasoning loop
* ✅ Defensive JSON parsing
* ✅ Iteration guard (loop safety)

---

## 🧠 Architecture

```
User Log Input
        ↓
LLM (Reasoning Engine)
        ↓
Tool Controller (Deterministic Execution)
        ↓
┌──────────────────────────────┐
│ detect_error_type()          │
│ suggest_root_cause()         │
│ suggest_debug_steps()        │
└──────────────────────────────┘
        ↓
Structured Final Report
```

The **LLM decides what to do**,
The **controller enforces correctness**,
The **tools execute deterministically**.

---

## 🛠 Implemented Tools

### 1️⃣ detect_error_type(log_text)

Hybrid-ready classification of:

* Segmentation fault (signal 11)
* Memory issues
* Race condition
* Deadlock
* Unknown errors

Returns structured output:

```json
{
  "error_type": "segmentation_fault",
  "confidence": "high"
}
```

---

### 2️⃣ suggest_root_cause(error_type)

Maps error type to probable root cause.

---

### 3️⃣ suggest_debug_steps(error_type)

Returns actionable debugging recommendations:

* AddressSanitizer
* ThreadSanitizer
* Valgrind
* Lock analysis
* Stack trace inspection

---

## 🚀 How To Run

### 1️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

Activate (Windows):

```bash
.venv\Scripts\activate
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Run the Agent

```bash
python main.py
```

Paste your log and press **Enter on an empty line** to start analysis.

---

## 🧪 Example Input

```
Application crashed with signal 11
Segmentation fault at address 0x000000
Stack trace:
main.cpp:45
```

---

## 📊 Example Output

```
--- ANALYSIS REPORT ---
Error Type : segmentation_fault
Root Cause : Likely null pointer dereference, invalid memory access, or use-after-free.
Debug Steps:
  - Run with AddressSanitizer enabled.
  - Check for null pointer dereference.
  - Inspect stack trace for invalid access.
-------------------------
```

---

## ⚙ Design Principles

This project emphasizes:

* Deterministic tool execution
* Strict JSON communication contract
* One-action-at-a-time reasoning
* Defensive parsing with retry
* Iteration guard to prevent infinite loops
* Clear separation of LLM and tool logic

---

## 📁 Project Structure

```
cpp-log-agent/
│
├── app/
│   ├── agent.py
│   ├── controller.py
│   ├── tools.py
│   ├── prompts.py
│   └── utils.py
│
├── logs/
│   └── sample_log.txt
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🧩 Future Enhancements

* Hybrid LLM fallback classification
* Cross-session memory
* REST API version (FastAPI)
* RAG-based knowledge grounding
* Performance benchmarking
* Evaluation metrics

---

## 🎯 Why This Project Matters

This project demonstrates:

* Agentic AI orchestration
* Structured tool integration
* System-level AI backend design
* Production-style defensive programming
* Controlled reasoning using ReAct pattern

It is designed to showcase AI Systems Engineering capability rather than simple prompt usage.

---

## 📌 Author Goal

This project was built as part of transitioning from systems-level C++ engineering into structured Agentic AI development, combining debugging experience with LLM orchestration design.

---

⭐ If you find this interesting, feel free to fork and extend.
