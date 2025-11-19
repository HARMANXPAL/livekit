# 🎙 LiveKit Intelligent Interruption Handler  
## 🚀 Overview  
This project enhances LiveKit’s conversational AI agent with an intelligent **voice interruption filtering system**.

It prevents false interruptions when users say filler words like:
uh, umm, hmm, haan

But still allows **real user interruptions**, such as:

stop, wait, hold on, no not that one

This creates a smooth and natural interaction experience with no unnecessary TTS cutoffs.

---

# 🧠 Features

### ✔ Ignore filler words when the agent is speaking  
The agent continues speaking if the user only says fillers like "uh", "umm", etc.

### ✔ Detect meaningful interruptions instantly  
If **any real word** is present, e.g., “stop” → the agent immediately stops speaking.

### ✔ Accept filler words when the agent is NOT speaking  
If the agent is quiet, fillers are treated as normal user speech.

### ✔ Background noise filtering  
Low-confidence ASR transcripts such as “hmm yeah” are ignored automatically.

### ✔ Fully configurable  
You can add or modify ignored fillers using the environment variable:

IGNORED_FILLERS=uh,umm,hmm,haan

---

# 🏗 Project Structure

livekit/
│
├── src/
│ ├── interrupt_handler.py # Interruption logic
│ ├── agent.py # LiveKit agent integration
│ ├── config.py # Environment loader
│ └── init.py
│
├── tests/
│ └── test_interrupt_handler.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE

---

# 🔍 How It Works (Logic Summary)

### 1️⃣ When LiveKit sends an ASR transcript  
The system checks:

- Whether the agent is currently speaking  
- ASR confidence score  
- Whether the text contains only fillers or real speech  

### 2️⃣ Decision Table

| Transcript | Agent Speaking? | Decision |
|-----------|----------------|----------|
| “umm hmm” | Yes | Ignore (filler-only) |
| “umm stop” | Yes | Interrupt agent |
| “umm” | No | Valid speech |
| “hmm yeah” with low confidence | Yes | Ignore (background) |

### 3️⃣ Result  
Smooth, human-like conversational flow without accidental cutoffs.

---

# ⚙ Installation

Install dependencies:

pip install -r requirements.txt

(optional) Create `.env` from template:

cp .env.example .env


---

# ▶️ Running the Agent

Integrate `AI_Agent` into your LiveKit event loop and run:
python src/agent.py

---

# 🧪 Running Tests

python -m unittest

---

# 📌 Known Limitations

- Whisper may mis-detect fillers sometimes  
- In extremely fast speech, mixed-language tokens may behave unpredictably  
- Confidence threshold may need tuning based on microphone quality  

---

# 📜 License  
MIT License

---


LiveKit Interruption Handler Implementation  


