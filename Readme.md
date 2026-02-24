# ⚔️ ARENA — 4 AI Gladiators. Zero Mercy.

> A real-time **multi-agent AI debate battle** built with Streamlit and Groq. Four distinct AI personalities tear each other apart over any topic you throw at them — and you can jump in too. A Supreme Judge delivers the final verdict.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=flat-square&logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-Ultra--Fast_Inference-orange?style=flat-square)
![LLaMA](https://img.shields.io/badge/LLaMA-3.1_%26_3.3-blueviolet?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🎬 What Is This?

**ARENA** drops 4 AI agents with radically different personalities into a live debate. They don't just respond to the topic — they **attack each other by name**, quote each other's arguments, and tear them apart in real time. You can jump in at any point and watch them all turn on you. When the carnage is over, a Supreme Judge reviews the full transcript and declares a winner.

---

## 🥊 Meet The Gladiators

| Agent | Icon | Weapon | Model |
|-------|------|--------|-------|
| **THE RATIONALIST** | 🧠 | Surgical logic. Evidence. Cold demolition. | LLaMA 3.3 70B |
| **THE CONTRARIAN** | 🔥 | Flips every assumption. Destroys consensus. | LLaMA 3.1 70B |
| **THE VISIONARY** | 🚀 | Reframes the entire fight at a higher level. | LLaMA 3.1 8B |
| **THE PRAGMATIST** | ⚙️ | Kills beautiful theories with ugly reality. | LLaMA 3.3 70B |
| **SUPREME JUDGE** | 👑 | Reviews full carnage. Delivers final verdict. | LLaMA 3.3 70B |

---

## ✨ Features

- 🤖 **4 Distinct AI Personalities** — Each with a unique attack style, tone, and strategy
- ⚡ **Real-Time Inter-Agent Combat** — Agents see what the previous agent just said and attack them directly by name
- 👤 **Human Participation** — Jump into the debate at any time; all 4 AIs will respond to you
- 🔄 **Unlimited Rounds** — Keep fighting as many rounds as you want
- 📊 **Live Stats Sidebar** — Track rounds, arguments, and your own moves in real time
- 👑 **Supreme Verdict** — A Judge agent reviews the full transcript and picks a winner, MVP argument, weakest link, and final truth
- 🔁 **Model Fallback Chain** — Automatically retries with backup models if one goes down
- 🎨 **Cinematic Dark UI** — Animated Orbitron title, glowing debate cards, pulsing thinking indicators

---

## 🗂 Project Structure

```
arena/
├── arena.py            # Full Streamlit application
├── requirements.txt    # Python dependencies
├── .env                # API keys (not committed)
├── .gitignore
└── arena/              # Supporting assets folder (if any)
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/arena-ai-debate.git
cd arena-ai-debate
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> Get your free Groq API key at [console.groq.com](https://console.groq.com)

### 5. Run the app

```bash
streamlit run arena.py
```

Open [http://localhost:8501](http://localhost:8501) and enter the arena.

---

## 🎮 How To Use

```
1. Enter a debate topic (the more controversial, the better)
2. Optionally drop your opening argument
3. Click "ENTER THE ARENA" — Round 1 begins automatically
4. Watch the 4 gladiators tear each other apart
5. Click "FIGHT ANOTHER ROUND" for more chaos
6. Type in the chat box at any time to join the fight
7. Click "CALL THE JUDGE" when you're ready for the verdict
```

### 💡 Topic Ideas

```
"AI will make human creativity worthless"
"Democracy is a failed experiment"
"Hustle culture is modern slavery"
"Space exploration is a waste of money"
"Free will is an illusion"
"Social media has done more harm than good"
```

---

## ⚙️ How It Works

```
User enters topic
      ↓
Round 1 launches automatically
      ↓
For each agent (RATIONALIST → CONTRARIAN → VISIONARY → PRAGMATIST):
  - Reads full debate history so far
  - Attacks the most recent speaker by name
  - Appends response to history (next agent sees it immediately)
      ↓
User can jump in with chat input at any time
  → All 4 agents respond to the human's message
      ↓
"Call the Judge" triggers SUPREME JUDGE agent
  → Reviews full transcript
  → Delivers: Winner / MVP Argument / Weakest Link / Final Truth
```

---

## 🛡️ Model Fallback System

If a model is unavailable or rate-limited, ARENA automatically tries the next model in the chain:

```python
FALLBACK_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "llama3-groq-70b-8192-tool-use-preview",
    "llama3-groq-8b-8192-tool-use-preview",
]
```

Fallback models are marked with a `↩` badge in the UI so you always know what ran.

---

## 🎨 UI Highlights

- **Animated rainbow title** — Shimmer gradient on `ARENA` in Orbitron font
- **Glowing debate cards** — Each agent has a unique color with a matching left-border glow
- **Pulsing "thinking" indicator** — Shown while each agent is generating
- **Dramatic taunt lines** — e.g. *"🧠 RATIONALIST is sharpening the blade..."*
- **Round headers** — Clear visual separation between debate rounds
- **Verdict box** — Red-bordered panel with full judge output in `pre-wrap` format

---

## 📦 Dependencies

```
streamlit
groq
python-dotenv
```

---

## 🔒 Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | ✅ Yes | Your Groq API key from console.groq.com |

---

## 🤝 Contributing

Want to add a 5th gladiator? A new personality? A scoring system? PRs are welcome — just open an issue first to discuss.

---

## 📄 License

[MIT](LICENSE)

---

<div align="center">
  <sub>⚔️ ARENA · 4 AI Gladiators · Zero Mercy · Built with Groq + Streamlit</sub>
</div>
