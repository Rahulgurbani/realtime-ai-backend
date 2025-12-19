import os
from groq import Groq
from dotenv import load_dotenv
from app.db import supabase

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_session_summary(session_id: str):
    # Fetch all events for the session
    events = supabase.table("session_events") \
        .select("event_type, content") \
        .eq("session_id", session_id) \
        .order("created_at") \
        .execute()

    if not events.data:
        return

    conversation = ""
    for event in events.data:
        role = "User" if event["event_type"] == "user_message" else "AI"
        conversation += f"{role}: {event['content']}\n"

    prompt = f"""
Summarize the following conversation in 4–5 concise bullet points.
Focus on the user's intent and the AI's responses.

Conversation:
{conversation}
"""

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    summary = completion.choices[0].message.content

    # Store summary in sessions table
    supabase.table("sessions").update({
        "summary": summary
    }).eq("session_id", session_id).execute()
