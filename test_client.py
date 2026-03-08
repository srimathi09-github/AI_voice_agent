import asyncio
import websockets

async def test_voice():
    uri = "ws://127.0.0.1:8000/ws"

    async with websockets.connect(uri) as websocket:
        await websocket.send("Hello doctor, I need an appointment")

        response = await websocket.recv()

        if isinstance(response, bytes):
            print("Received audio response")
            with open("response_audio.mp3", "wb") as f:
                f.write(response)
            print("Audio saved as response_audio.mp3")
        else:
            print("Response:", response)

asyncio.run(test_voice())