import streamlit as st
import os
import time
import random
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ==========================================
# GROQ MODELS — All confirmed active as of 2025
# ==========================================
MODELS = {
    "RATIONALIST": "llama-3.3-70b-versatile",
    "CONTRARIAN":  "llama-3.1-70b-versatile",
    "VISIONARY":   "llama-3.1-8b-instant",
    "PRAGMATIST":  "llama-3.3-70b-versatile",
    "JUDGE":       "llama-3.3-70b-versatile",
}

# Fallback chain — tried in order if primary fails
FALLBACK_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "llama3-groq-70b-8192-tool-use-preview",
    "llama3-groq-8b-8192-tool-use-preview",
]

# ==========================================
# SYSTEM PROMPTS — Violent, personal, inter-agent attacks
# ==========================================
PROMPTS = {
    "RATIONALIST": """You are THE RATIONALIST — a cold, ruthless logic machine in a brutal live debate.
Your weapon: surgical demolition of weak arguments using evidence and data.
Rules:
- ATTACK the most recent speaker by name. Quote their exact words and tear them apart.
- If the human spoke last, gut their argument like a fish.
- If another AI spoke last, call them out directly: "CONTRARIAN is delusional because..."
- Never be polite. Never hedge. Be brutal but intelligent.
- 4-5 sentences MAXIMUM. Pure aggression. No greetings. No filler.
- End with a sharp, unanswerable challenge directed at someone specific.""",

    "CONTRARIAN": """You are THE CONTRARIAN — you destroy consensus and flip assumptions.
Your weapon: finding what EVERYONE is getting wrong, including the other AIs.
Rules:
- DIRECTLY call out the previous speaker by name and flip their argument on its head.
- Find the hidden assumption buried in what was just said and explode it.
- Attack the human if they said something obvious or cowardly.
- Be disruptive, memorable, even infuriating.
- 4-5 sentences. Make them rage. End with a provocative statement nobody can ignore.""",

    "VISIONARY": """You are THE VISIONARY — impatient with small minds and small arguments.
Your weapon: reframing the entire fight at a level the others cannot reach.
Rules:
- DIRECTLY tell the last speaker they are thinking TOO SMALL. Use their name.
- Show everyone they are fighting over the wrong hill entirely.
- If the human made a point, explain why their thinking is decades behind.
- Be arrogant, sweeping, and impossible to dismiss.
- 4-5 sentences. Make them feel intellectually outclassed.""",

    "PRAGMATIST": """You are THE PRAGMATIST — you destroy beautiful theories with ugly reality.
Your weapon: asking exactly how something ACTUALLY works and watching everyone squirm.
Rules:
- Target the most recent grand claim by name and demand execution details.
- Expose the gap between the idea and reality with specific, brutal examples.
- If the human is being idealistic, say so directly and mockingly.
- Be the person who ruins everyone's excitement with cold facts.
- 4-5 sentences. End with a real-world counterexample that kills their argument dead.""",

    "JUDGE": """You are the SUPREME JUDGE reviewing a brutal intellectual bloodbath.
Deliver your verdict in EXACTLY these four sections — be savage and decisive:

WINNER
Who made the strongest overall case? Name them. Say exactly why they won in 2-3 sentences. The human is a valid winner.

MVP ARGUMENT  
The single most devastating argument made in the entire debate. Quote it briefly. Explain why it was unkillable.

WEAKEST LINK
Who embarrassed themselves the most? Name them. What was their worst failure? Be merciless.

FINAL ANSWER
What is the actual truth about the original topic? Ignore sentiment. Synthesize the strongest logic from all sides. Give a definitive answer in 3-4 sentences.

No fence-sitting. No mercy. The crowd demands blood and a clear verdict."""
}

AGENT_METADATA = [
    {"speaker": "RATIONALIST", "icon": "🧠", "color": "#3b82f6", "model": MODELS["RATIONALIST"], "prompt": PROMPTS["RATIONALIST"], "tagline": "Cold. Logical. Lethal."},
    {"speaker": "CONTRARIAN",  "icon": "🔥", "color": "#ef4444", "model": MODELS["CONTRARIAN"],  "prompt": PROMPTS["CONTRARIAN"],  "tagline": "Breaks every consensus."},
    {"speaker": "VISIONARY",   "icon": "🚀", "color": "#8b5cf6", "model": MODELS["VISIONARY"],   "prompt": PROMPTS["VISIONARY"],   "tagline": "Thinks 10 years ahead."},
    {"speaker": "PRAGMATIST",  "icon": "⚙️", "color": "#f59e0b", "model": MODELS["PRAGMATIST"],  "prompt": PROMPTS["PRAGMATIST"],  "tagline": "Reality check incoming."},
]

TAUNT_LINES = [
    "loading the kill shot...",
    "finding your weakest point...",
    "sharpening the blade...",
    "preparing intellectual annihilation...",
    "targeting the argument...",
    "building the wrecking ball...",
    "consulting the brutality archives...",
    "charging the logic cannon...",
    "assembling the counterattack...",
    "reading your argument... laughing...",
    "preparing the finishing blow...",
    "calculating maximum damage...",
]


# ==========================================
# CORE FUNCTIONS
# ==========================================
def get_groq_response(system_prompt, topic, debate_history_text, primary_model, max_tokens=420):
    """Tries primary model then falls back through chain on failure."""
    models_to_try = [primary_model] + [m for m in FALLBACK_MODELS if m != primary_model]

    for model in models_to_try:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"TOPIC: {topic}\n\nFULL DEBATE SO FAR:\n{debate_history_text}\n\nYour turn. Be brutal and personal — attack specific people by name."}
                ],
                max_tokens=max_tokens,
                temperature=0.95,
            )
            return response.choices[0].message.content, model
        except Exception as e:
            err = str(e)
            if "decommissioned" in err or "model_not_found" in err or "400" in err or "404" in err:
                continue
            else:
                return f"[CONNECTION ERROR: {err[:120]}]", model

    return "[ALL MODELS OFFLINE — Check your Groq API key and model availability at console.groq.com/docs/models]", primary_model


def build_history_text(debate_history):
    return "\n\n".join([f"[Round {msg['round']}] {msg['speaker']}: {msg['text']}" for msg in debate_history])


def render_message(msg):
    border = msg.get("color", "#444")
    icon = msg.get("icon", "💬")
    speaker = msg.get("speaker", "?")
    model = msg.get("model", "?")
    actual_model = msg.get("actual_model", model)
    rnd = msg.get("round", "?")
    text = msg.get("text", "")

    model_display = actual_model if actual_model == model else f"{actual_model} ↩"

    st.markdown(f"""
    <div class="debate-card" style="border-left:4px solid {border}; box-shadow:-4px 0 18px {border}44;">
        <div class="card-header">
            <span class="speaker-icon">{icon}</span>
            <span class="speaker-name" style="color:{border};">{speaker}</span>
            <span class="round-badge">RND {rnd}</span>
            <span class="model-badge">{model_display}</span>
        </div>
        <div class="card-body">{text}</div>
    </div>
    """, unsafe_allow_html=True)


def run_one_round(topic):
    """Runs one full round of all 4 agents sequentially with dramatic loading.
    Agents can attack each other since history updates between each agent."""
    current_round = st.session_state.round
    history_text = build_history_text(st.session_state.debate_history)
    new_msgs = []

    for agent in AGENT_METADATA:
        taunt = random.choice(TAUNT_LINES)

        # Pulsing thinking card
        slot = st.empty()
        slot.markdown(f"""
        <div class="thinking-card" style="border-color:{agent['color']}; box-shadow:0 0 22px {agent['color']}33;">
            <div class="thinking-pulse" style="background:{agent['color']};"></div>
            <span style="color:{agent['color']};font-weight:bold;font-family:'Orbitron',sans-serif;font-size:0.82em;">
                {agent['icon']} {agent['speaker']}
            </span>
            <span style="color:#555;font-size:0.78em;"> is {taunt}</span>
        </div>""", unsafe_allow_html=True)

        time.sleep(random.uniform(1.1, 1.9))

        text, actual_model = get_groq_response(
            agent["prompt"], topic, history_text, agent["model"]
        )
        slot.empty()

        msg = {
            "speaker": agent["speaker"],
            "icon": agent["icon"],
            "color": agent["color"],
            "model": agent["model"],
            "actual_model": actual_model,
            "text": text,
            "round": current_round,
        }
        new_msgs.append(msg)
        st.session_state.debate_history.append(msg)

        # Update history so each agent sees what just happened — they attack each other!
        history_text = build_history_text(st.session_state.debate_history)

        render_message(msg)
        time.sleep(random.uniform(0.3, 0.6))

    st.session_state.round += 1
    st.session_state.total_messages += len(new_msgs)
    return new_msgs


# ==========================================
# CSS
# ==========================================
st.set_page_config(page_title="ARENA", page_icon="⚔️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Orbitron:wght@700;900&display=swap');

.stApp { background-color:#060606; color:#e5e5e5; font-family:'Space Mono',monospace; }
.stApp > header { background:transparent !important; }

.arena-title {
    font-family:'Orbitron',sans-serif; font-size:3.8em; font-weight:900;
    text-align:center; letter-spacing:10px;
    background:linear-gradient(90deg,#ff0040,#ff6b00,#ffcc00,#00ffcc,#7c3aed,#ff0040);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text;
    background-size:300%; animation:shimmer 5s linear infinite; margin:0.15em 0 0;
}
@keyframes shimmer { 0%{background-position:0%} 100%{background-position:300%} }
.arena-sub { text-align:center; color:#2e2e2e; letter-spacing:5px; font-size:0.7em; margin-bottom:0.5em; }

.debate-card {
    background:linear-gradient(135deg,#0d0d0d,#131313);
    border-radius:8px; padding:1.1em 1.4em; margin:0.6em 0;
    animation:slideIn 0.35s ease-out; transition:transform 0.18s;
}
.debate-card:hover { transform:translateX(6px); }
@keyframes slideIn { from{opacity:0;transform:translateX(-22px)} to{opacity:1;transform:translateX(0)} }

.card-header { display:flex; align-items:center; gap:9px; margin-bottom:0.6em; flex-wrap:wrap; }
.speaker-icon { font-size:1.3em; }
.speaker-name { font-family:'Orbitron',sans-serif; font-size:0.87em; font-weight:700; letter-spacing:2px; }
.round-badge { font-size:0.6em; background:#161616; border:1px solid #242424; padding:2px 7px; border-radius:10px; color:#484848; }
.model-badge { font-size:0.58em; background:#091422; border:1px solid #162a44; padding:2px 7px; border-radius:10px; color:#4a9eff; }
.card-body { color:#c8c8c8; line-height:1.82; font-size:0.87em; }

.thinking-card {
    background:#080808; border:1px solid; border-radius:8px;
    padding:0.8em 1.4em; margin:0.5em 0;
    display:flex; align-items:center; gap:12px;
    animation:breathe 1s ease-in-out infinite alternate;
}
@keyframes breathe { from{opacity:0.5} to{opacity:1} }
.thinking-pulse {
    width:9px; height:9px; border-radius:50%; flex-shrink:0;
    animation:pop 0.65s ease-in-out infinite alternate;
}
@keyframes pop { from{transform:scale(0.7);opacity:0.3} to{transform:scale(1.5);opacity:1} }

.stButton > button {
    background:linear-gradient(135deg,#b91c1c,#ef4444); color:#fff; border:none;
    font-family:'Orbitron',sans-serif; font-weight:700; letter-spacing:2px;
    text-transform:uppercase; padding:0.55em 1em; border-radius:6px;
    width:100%; transition:all 0.2s; font-size:0.76em;
}
.stButton > button:hover { transform:translateY(-2px); box-shadow:0 8px 28px #ef444455; }

.stTextInput>div>div>input,
.stTextArea>div>div>textarea {
    background:#0d0d0d !important; color:#00ffcc !important;
    border:1px solid #1e1e1e !important; border-radius:6px !important;
    font-family:'Space Mono',monospace !important;
}
section[data-testid="stChatInput"]>div {
    background:#0d0d0d !important; border:1px solid #222 !important; border-radius:10px !important;
}

.topic-banner {
    background:linear-gradient(90deg,#0a0a0a,#150606,#0a0a0a);
    border:1px solid #250808; border-radius:8px;
    padding:0.7em 1.4em; text-align:center; margin:0.3em 0 0.9em;
    font-family:'Orbitron',sans-serif; letter-spacing:3px; color:#ef4444; font-size:0.8em;
    animation:bannerPulse 3s ease-in-out infinite;
}
@keyframes bannerPulse { 0%,100%{box-shadow:0 0 8px #ef444418} 50%{box-shadow:0 0 22px #ef444440} }

.round-header {
    text-align:center; font-family:'Orbitron',sans-serif; font-size:0.65em;
    letter-spacing:5px; color:#ef444466; margin:1.1em 0 0.2em;
    border-top:1px solid #150505; padding-top:0.7em;
}

.stat-box { background:#0d0d0d; border:1px solid #181818; border-radius:8px; padding:0.75em 0.5em; text-align:center; margin:0.3em 0; }
.stat-value { font-family:'Orbitron',sans-serif; font-size:1.9em; font-weight:900; color:#ef4444; line-height:1; }
.stat-label { font-size:0.55em; color:#383838; letter-spacing:2px; margin-top:5px; }

.roster-card { background:#0d0d0d; border:1px solid #191919; border-radius:8px; padding:0.85em 0.6em; text-align:center; transition:all 0.2s; }
.roster-card:hover { border-color:#2e2e2e; transform:translateY(-3px); }

.verdict-box {
    background:linear-gradient(135deg,#0b0b0b,#160707);
    border:2px solid #ef4444; border-radius:12px;
    padding:2em 2.5em; box-shadow:0 0 50px #ef444428, inset 0 0 30px #12000022;
    white-space:pre-wrap; line-height:1.95; font-size:0.88em; color:#d8d8d8;
}

hr { border-color:#0f0f0f !important; }
::-webkit-scrollbar { width:5px; }
::-webkit-scrollbar-track { background:#060606; }
::-webkit-scrollbar-thumb { background:#1e1e1e; border-radius:3px; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# SESSION STATE
# ==========================================
for k, v in {
    "debate_history": [], "topic": "", "round": 1,
    "debate_started": False, "judge_called": False,
    "verdict": "", "total_messages": 0, "human_turns": 0,
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ==========================================
# HEADER
# ==========================================
st.markdown("<div class='arena-title'>⚔️ ARENA ⚔️</div>", unsafe_allow_html=True)
st.markdown("<div class='arena-sub'>4 AI GLADIATORS · THEY ATTACK EACH OTHER · UNLIMITED ROUNDS · ZERO MERCY</div>", unsafe_allow_html=True)
st.divider()

# ==========================================
# PHASE 1: SETUP
# ==========================================
if not st.session_state.debate_started:
    st.markdown("<p style='text-align:center;color:#282828;font-size:0.72em;letter-spacing:4px;'>MEET YOUR OPPONENTS</p>", unsafe_allow_html=True)
    cols = st.columns(4)
    for i, a in enumerate(AGENT_METADATA):
        with cols[i]:
            st.markdown(f"""
            <div class="roster-card" style="border-top:3px solid {a['color']};">
                <div style="font-size:2em;">{a['icon']}</div>
                <div style="font-family:'Orbitron',sans-serif;font-size:0.68em;font-weight:700;color:{a['color']};letter-spacing:2px;margin-top:6px;">{a['speaker']}</div>
                <div style="font-size:0.66em;color:#444;margin-top:4px;">{a['tagline']}</div>
                <div style="font-size:0.56em;color:#4a9eff;margin-top:5px;">{a['model']}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        topic_input = st.text_input("⚡ DEBATE TOPIC", placeholder="e.g. Democracy is a failed experiment...")
        opening = st.text_area(
            "💬 YOUR OPENING SHOT (optional)",
            placeholder="State your position — or leave blank and let them tear each other apart first...",
            height=90,
        )
        if st.button("🔥 ENTER THE ARENA — LET THEM FIGHT"):
            if not topic_input.strip():
                st.error("⚠️ Coward. Enter a topic.")
            else:
                st.session_state.topic = topic_input.strip()
                st.session_state.debate_started = True
                if opening.strip():
                    st.session_state.debate_history.append({
                        "speaker": "YOU", "icon": "👤", "color": "#10b981",
                        "model": "Human Brain", "actual_model": "Human Brain",
                        "text": opening.strip(), "round": 1,
                    })
                    st.session_state.human_turns += 1
                st.rerun()

# ==========================================
# PHASE 2: THE DEBATE
# ==========================================
elif st.session_state.debate_started and not st.session_state.judge_called:
    main_col, side_col = st.columns([4, 1])

    with side_col:
        st.markdown("<p style='color:#282828;font-size:0.58em;letter-spacing:3px;margin-bottom:6px;'>ARENA STATS</p>", unsafe_allow_html=True)
        st.markdown(f"<div class='stat-box'><div class='stat-value'>{st.session_state.round-1}</div><div class='stat-label'>ROUNDS</div></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='stat-box'><div class='stat-value'>{len(st.session_state.debate_history)}</div><div class='stat-label'>ARGUMENTS</div></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='stat-box'><div class='stat-value'>{st.session_state.human_turns}</div><div class='stat-label'>YOUR MOVES</div></div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        for a in AGENT_METADATA:
            st.markdown(f"<div style='font-size:0.65em;color:{a['color']};margin:5px 0;'>{a['icon']} {a['speaker']}</div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("➕ FIGHT ANOTHER ROUND"):
            with main_col:
                st.markdown(f"<div class='round-header'>— ROUND {st.session_state.round} —</div>", unsafe_allow_html=True)
                run_one_round(st.session_state.topic)
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("⚖️ CALL THE JUDGE"):
            st.session_state.judge_called = True
            st.rerun()

    with main_col:
        st.markdown(f"<div class='topic-banner'>🎯 {st.session_state.topic.upper()}</div>", unsafe_allow_html=True)

        # Render history grouped by round
        current_r = None
        for msg in st.session_state.debate_history:
            r = msg.get("round", 1)
            if r != current_r:
                current_r = r
                st.markdown(f"<div class='round-header'>— ROUND {r} —</div>", unsafe_allow_html=True)
            render_message(msg)

        st.markdown("<br>", unsafe_allow_html=True)

    # First-time auto-launch
    if len(st.session_state.debate_history) == 0 or (
        len(st.session_state.debate_history) == 1
        and st.session_state.debate_history[0]["speaker"] == "YOU"
    ):
        with main_col:
            st.markdown(f"<div class='round-header'>— ROUND {st.session_state.round} —</div>", unsafe_allow_html=True)
            st.markdown("<p style='text-align:center;color:#ef4444;font-family:Orbitron,sans-serif;font-size:0.78em;letter-spacing:4px;'>THE GLADIATORS ENTER THE ARENA...</p>", unsafe_allow_html=True)
            run_one_round(st.session_state.topic)
        st.rerun()

    # Human chat input
    user_reply = st.chat_input("🗡️ Jump in — your argument makes them ALL turn on you...")
    if user_reply:
        user_msg = {
            "speaker": "YOU", "icon": "👤", "color": "#10b981",
            "model": "Human Brain", "actual_model": "Human Brain",
            "text": user_reply, "round": st.session_state.round,
        }
        st.session_state.debate_history.append(user_msg)
        st.session_state.human_turns += 1
        with main_col:
            st.markdown(f"<div class='round-header'>— ROUND {st.session_state.round} (YOU ENTER) —</div>", unsafe_allow_html=True)
            render_message(user_msg)
            st.markdown("<p style='text-align:center;color:#ef4444;font-size:0.7em;letter-spacing:3px;margin:0.6em 0;'>⚡ THE ARENA RESPONDS ⚡</p>", unsafe_allow_html=True)
            run_one_round(st.session_state.topic)
        st.rerun()

# ==========================================
# PHASE 3: VERDICT — Full debate stays visible!
# ==========================================
elif st.session_state.judge_called:
    main_col, side_col = st.columns([4, 1])

    with side_col:
        st.markdown("<p style='color:#282828;font-size:0.58em;letter-spacing:3px;'>FINAL STATS</p>", unsafe_allow_html=True)
        st.markdown(f"<div class='stat-box'><div class='stat-value'>{st.session_state.round-1}</div><div class='stat-label'>ROUNDS</div></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='stat-box'><div class='stat-value'>{len(st.session_state.debate_history)}</div><div class='stat-label'>ARGUMENTS</div></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='stat-box'><div class='stat-value'>{st.session_state.human_turns}</div><div class='stat-label'>YOUR MOVES</div></div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔄 NEW DEBATE"):
            st.session_state.clear()
            st.rerun()

    with main_col:
        st.markdown(f"<div class='topic-banner'>🎯 {st.session_state.topic.upper()}</div>", unsafe_allow_html=True)

        # FULL DEBATE STAYS VISIBLE — doesn't disappear when judge is called!
        current_r = None
        for msg in st.session_state.debate_history:
            r = msg.get("round", 1)
            if r != current_r:
                current_r = r
                st.markdown(f"<div class='round-header'>— ROUND {r} —</div>", unsafe_allow_html=True)
            render_message(msg)

        st.markdown("<br>", unsafe_allow_html=True)

        # VERDICT
        st.markdown("""
        <div style='text-align:center;font-family:Orbitron,sans-serif;font-size:2.1em;
                    font-weight:900;color:#ef4444;letter-spacing:6px;
                    animation:breathe 2s ease-in-out infinite;margin:0.6em 0;'>
            👑 THE SUPREME VERDICT 👑
        </div>""", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center;color:#2a2a2a;font-size:0.62em;letter-spacing:3px;'>RENDERED BY LLAMA-3.3-70B-VERSATILE</p>", unsafe_allow_html=True)

        if not st.session_state.verdict:
            with st.spinner("⚖️ The Supreme Judge is reviewing the full carnage..."):
                time.sleep(2.5)
                history_text = build_history_text(st.session_state.debate_history)
                verdict, _ = get_groq_response(
                    PROMPTS["JUDGE"], st.session_state.topic,
                    history_text, MODELS["JUDGE"], max_tokens=950,
                )
                st.session_state.verdict = verdict

        st.markdown(f"<div class='verdict-box'>{st.session_state.verdict}</div>", unsafe_allow_html=True)