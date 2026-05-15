from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import json

app = FastAPI()

# Store Connected Users
# { user_id : websocket }

connected_users = {}

@app.websocket("/ws/{user_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    user_id: str
):

    await websocket.accept()

    # Save User Connection
    connected_users[user_id] = websocket

    print(f"{user_id} Connected")

    try:

        while True:

            # Receive Message
            data = await websocket.receive_text()

            message_data = json.loads(data)

            sender_id = message_data["sender_id"]

            receiver_id = message_data["receiver_id"]

            message = message_data["message"]

            print(f"{sender_id} -> {receiver_id}: {message}")

            # Send only to Receiver
            if receiver_id in connected_users:

                receiver_socket = connected_users[receiver_id]

                await receiver_socket.send_text(

                    json.dumps({

                        "sender_id": sender_id,

                        "message": message

                    })

                )

    except WebSocketDisconnect:

        # Remove User
        connected_users.pop(user_id, None)

        print(f"{user_id} Disconnected")