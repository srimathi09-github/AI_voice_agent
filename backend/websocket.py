from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from agent.agent import process_request

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    try:
        while True:
            data = await websocket.receive_text()

            print("User:", data)

            response = await process_request(data)

            await websocket.send_text(response)

    except WebSocketDisconnect:
        print("Client disconnected")