"""WebSocket gateway router for chat.

Universal WebSocket endpoint that routes incoming JSON messages to chat controllers based on the ``stream`` field.
"""

from typing import Any, Optional

from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from pydantic import BaseModel

from infrastructure.services.handlers import handle_get_messages, handle_create_message
from infrastructure.db.database import SessionLocal

router = APIRouter(tags=["websocket-chat"])


class WsMessageIn(BaseModel):
    stream: str
    headers: Optional[dict[str, str]] = None
    params: Optional[dict[str, Any]] = None
    body: Optional[dict[str, Any]] = None


class WsMessageOut(BaseModel):
    stream: str
    status: int
    data: Optional[dict[str, Any]] = None
    error: Optional[str] = None


_ws_controllers: dict[str, callable] = {}


def ws_controller(stream: str):
    def decorator(func):
        _ws_controllers[stream] = func
        return func

    return decorator


@ws_controller("chat.get_messages")
async def _ws_chat_get_messages(
    headers: Optional[dict[str, str]],
    params: Optional[dict[str, Any]],
    body: Optional[dict[str, Any]],
    db,
) -> dict:
    params = params or {}
    return await handle_get_messages(
        db=db,
        user_id=int(params.get("user_id", 1)),
        last_id=int(params.get("last_id", 0)) if params else 0,
        keyword=params.get("keyword"),
        since_date=params.get("since_date"),
        to_date=params.get("to_date"),
        limit=params.get("limit"),
    )


@ws_controller("chat.create_message")
async def _ws_chat_create_message(
    headers: Optional[dict[str, str]],
    params: Optional[dict[str, Any]],
    body: Optional[dict[str, Any]],
    db,
) -> dict:
    body = body or {}
    return await handle_create_message(
        db=db,
        user_id=int(params.get("user_id", 1)) if params else 1,
        text=body.get("text", ""),
        reply_to=body.get("reply_to"),
    )


@router.websocket("/ws")
async def websocket_gateway(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            raw = await websocket.receive_text()

            try:
                msg = WsMessageIn.model_validate_json(raw)
            except Exception as e:
                await websocket.send_text(
                    WsMessageOut(
                        stream="",
                        status=400,
                        error=f"Invalid message format: {str(e)}",
                    ).model_dump_json()
                )
                continue

            stream = msg.stream
            controller = _ws_controllers.get(stream)

            if controller is None:
                await websocket.send_text(
                    WsMessageOut(
                        stream=stream,
                        status=404,
                        error=f"Unknown stream: {stream}",
                    ).model_dump_json()
                )
                continue

            db = SessionLocal()
            try:
                result = await controller(
                    headers=msg.headers,
                    params=msg.params,
                    body=msg.body,
                    db=db,
                )
                await websocket.send_text(
                    WsMessageOut(
                        stream=stream,
                        status=200,
                        data=result,
                    ).model_dump_json()
                )
            except Exception as e:
                await websocket.send_text(
                    WsMessageOut(
                        stream=stream,
                        status=500,
                        error=str(e),
                    ).model_dump_json()
                )
            finally:
                db.close()

    except WebSocketDisconnect:
        pass