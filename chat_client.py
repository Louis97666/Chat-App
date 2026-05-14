import socket
import threading # Possible to Read and type

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024).decode()
            if data:
                print(f"\n{data}")
            else:
                break
        except:
            break

def start_chat_client():
   # server_ip = "ddtzr-92-208-67-71.a.free.pinggy.link" "LINK WAS AUTOMATICALLY GENERATERD, WONT WORK"
    port = 34009 # The Port, provided by pinggy
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client_socket.connect((server_ip, port))
        
        # Thread start, Listening for Incomming messages
        threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()
        
        while True:
            msg = input("") # Insert Messages
            client_socket.send(msg.encode())
            if msg == "/exit":
                break
                
    except Exception as e:
        print(f"Connection-Error: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_chat_client()