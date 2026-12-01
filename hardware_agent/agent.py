import asyncio
import json
import websockets
import random

PORT = 8765

async def hardware_server(websocket):
    print("React Client connected to Hardware Abstraction Agent.")
    try:
        async for message in websocket:
            cmd = json.loads(message)
            action = cmd.get("action")
            
            if action == "CAPTURE_FACE_VECTOR":
                await asyncio.sleep(1.0)
                mock_vec = [round(random.uniform(-0.15, 0.15), 4) for _ in range(128)]
                await websocket.send(json.dumps({
                    "status": "SUCCESS",
                    "device": "Logitech_HD_C920",
                    "vector": mock_vec
                }))
                
            elif action == "SCAN_FINGERPRINT":
                await asyncio.sleep(1.5)
                mock_template = f"SIMULATED_FINGERPRINT_{random.randint(100000, 999999)}"
                await websocket.send(json.dumps({
                    "status": "SUCCESS",
                    "device": "SecuGen_Hamster_Plus_USB",
                    "template": mock_template
                }))
    except websockets.exceptions.ConnectionClosed:
        print("Web client disconnected.")

if __name__ == "__main__":
    print(f"CampusAI Local Hardware Agent listening on ws://localhost:{PORT}")
    start_server = websockets.serve(hardware_server, "localhost", PORT)
    asyncio.get_event_loop().run_until_complete(start_server)
    asyncio.get_event_loop().run_forever()
