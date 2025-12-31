from openai import OpenAI
from memory import save_name, get_name
from emotion import detect_emotion
from games import play_quiz, current
from teacher_db import log
from ollama_brain import offline_reply
import sys

client = OpenAI(api_key="YOUR_OPENAI_KEY_HERE")  # replace with your key

def aru_reply(msg):
    global current  # needed for quiz tracking
    msg_lower = msg.lower()

    # ----- OFFLINE MODE -----
    if "offline mode" in msg_lower:
        return "💻 Offline mode ON 😄 Ask me anything!"
    if msg_lower.startswith("offline"):
        return "💻 " + offline_reply(msg_lower.replace("offline", "").strip())

    # ----- NAME MEMORY -----
    if "my name is" in msg_lower or "call me" in msg_lower:
        # store last word as name
        name = msg.split()[-1].capitalize()
        save_name(name)
        return f"😄 Nice to meet you, {name}! I will remember your name ⭐"

    # ----- CALCULATOR -----
    if "calculate" in msg_lower or "what is" in msg_lower or "solve" in msg_lower:
        try:
            # Extract numbers and operators
            expression = "".join(c for c in msg if c in "0123456789+-*/(). ")
            return f"🧮 Answer is {eval(expression)}"
        except:
            return "😢 I cannot calculate that"

    # ----- START QUIZ -----
    if "quiz" in msg_lower or "game" in msg_lower or "play" in msg_lower:
        return play_quiz()

    # ----- QUIZ ANSWER -----
    if current is not None:
        return play_quiz(msg)

    # ----- EMOTION DETECTION -----
    emotion = detect_emotion(msg)
    emoji = {"happy":"😄","sad":"😢","angry":"😡"}.get(emotion,"🙂")

    # ----- SYSTEM PROMPT -----
    sys_prompt = f"""
    You are Aru's GPT 😊.
    Talk to children in simple, friendly language.
    Always use emojis 😄🎉
    Child feels {emotion}.
    """

    try:
        res = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role":"system","content":sys_prompt},
                {"role":"user","content":msg}
            ]
        )
        answer = res.choices[0].message.content
    except:
        answer = "😄 I’m not sure, but we can learn together! 🎉"

    return emoji + " " + answer
