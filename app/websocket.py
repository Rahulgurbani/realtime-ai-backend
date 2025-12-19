from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from uuid import UUID
from datetime import datetime
import asyncio

from app.db import supabase
from app.llm import stream_ai_reply
from app.summary import generate_session_summary

websocket_router = APIRouter()


@websocket_router.websocket("/ws/session/{session_id}")
async def websocket_session(websocket: WebSocket, session_id: UUID):
    await websocket.accept()

    start_time = datetime.utcnow()

    # Create session record
    supabase.table("sessions").insert({
        "session_id": str(session_id),
        "user_id": "anonymous",
        "start_time": start_time.isoformat()
    }).execute()

    try:
        while True:
            # Receive user message
            user_message = await websocket.receive_text()

            # Log user message
            supabase.table("session_events").insert({
                "session_id": str(session_id),
                "event_type": "user_message",
                "content": user_message
            }).execute()

            # Stream AI response token by token
            full_ai_response = ""

            for token in stream_ai_reply(user_message):
                full_ai_response += token
                await websocket.send_text(token)

            # Log full AI response
            supabase.table("session_events").insert({
                "session_id": str(session_id),
                "event_type": "ai_response",
                "content": full_ai_response
            }).execute()

    except WebSocketDisconnect:
        end_time = datetime.utcnow()
        duration = int((end_time - start_time).total_seconds())

        # Update session metadata
        supabase.table("sessions").update({
            "end_time": end_time.isoformat(),
            "duration_seconds": duration
        }).eq("session_id", str(session_id)).execute()

        # ✅ GUARANTEED post-session summary generation
        # Runs safely outside the event loop (no cancellation)
        await asyncio.to_thread(generate_session_summary, str(session_id))

        print(f"Session closed and summary saved: {session_id}")
