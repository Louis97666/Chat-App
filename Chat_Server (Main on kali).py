import socket
import select
import random

def start_chat_server():
    host = '0.0.0.0'
    port = 12345
    
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen(5)
    
    inputs = [server_socket]
    clients = {} # {socket: "Username"}

    print(f"Chat-Server runs on Port {port}...")

    while True:
        readable, _, _ = select.select(inputs, [], [])

        for s in readable:
            if s is server_socket:
                # New Connection
                conn, addr = s.accept()
                print(f"New Connection from {addr}")
                inputs.append(conn)
                conn.send("WELCOME: Please enter Your Username: ".encode())
            else:
                # Existing Client
                try:
                    data = s.recv(1024).decode().strip()
                    if data:
                        if s not in clients:
                            # First text is Name
                            clients[s] = data
                            print(f"User {data} has logged in.")
                            s.send(f"Hello {data}! Type /help for Commands.".encode())
                        else:
                            # --- COMMAND-LOGIC ---
                            if data.startswith("/msg "):
                                parts = data.split(" ", 2)
                                if len(parts) >= 3:
                                    target_name = parts[1]
                                    msg_content = parts[2]
                                    found = False
                                    for sock, name in clients.items():
                                        if name == target_name:
                                            sock.send(f"[Private Message from {clients[s]}]: {msg_content}".encode())
                                            found = True
                                    if not found:
                                        s.send(f"Error: User {target_name} not found.".encode())
                            
                            elif data == "/help":
                                s.send("Commands: /msg [Name] [Text], /joke, /roll, /exit".encode())

                            elif data == "/joke":
                                jokes = [
                                    "What was the spider doing on the computer? He was making a web-site!",
                                    "What is the biggest lie in the universe? I have read and agreed to the terms and conditions!",
                                    "Why did the computer go to the dentist? To get his blueTOOTH checked.",
                                    "My computer said my password is insecure. Well, maybe if it wasn’t forced to have such strict requirements it would be more confident."
                                ]
                                s.send(f"Server-Joke: {random.choice(jokes)}".encode())

                            elif data == "/roll":
                                wurf = random.randint(1, 6)
                                s.send(f"Server: You have rolled {wurf} ! 🎲".encode())

                            elif data == "/exit":
                                s.send("BYE: Disconnecting...".encode())
                                raise Exception("Client exit") # Jump towards 'except' Block For Deletion

                            else:
                                # Normal Broadcast for all 
                                print(f"{clients[s]}: {data}")
                                for sock in clients:
                                    if sock != s:
                                        sock.send(f"{clients[s]}: {data}".encode())
                    else:
                        # Client has Disconnected
                        raise Exception("Disconnected")
                except:
                    # Client Remove
                    if s in clients:
                        print(f"User {clients[s]} ist gegangen.")
                        del clients[s]
                    inputs.remove(s)
                    s.close()

if __name__ == "__main__":
    start_chat_server()