import socket
import threading
import sqlite3

HOST = '127.0.0.1'
PORT = 12345

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen()

print("✅ Server started on port", PORT)

clients = []
usernames = []

# ---------------- DATABASE ----------------
conn = sqlite3.connect("chat.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    username TEXT,
    message TEXT
)
""")

conn.commit()

# ---------------- BOT LOGIC ----------------
def get_auto_reply(msg):
    msg = msg.lower()

    if "hi" in msg or "hello" in msg:
        return "Hello! 😊"

    elif "how are you" in msg:
        return "I'm fine! How can I help you?"

    elif "name" in msg:
        return "I am Chat Bot 🤖"

    elif "bye" in msg:
        return "Goodbye! 👋"

    elif "project" in msg:
        return "This is a Python Chat Application 🚀"

    else:
        return "Sorry, I didn't understand that."

# ---------------- FUNCTIONS ----------------
def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            remove_client(client)

def remove_client(client):
    if client in clients:
        index = clients.index(client)
        username = usernames[index]

        clients.remove(client)
        usernames.remove(username)
        client.close()

        print(f"❌ {username} disconnected")
        broadcast(f"{username} left chat".encode())

def save_message(username, message):
    cursor.execute("INSERT INTO messages VALUES (?, ?)", (username, message))
    conn.commit()

def handle_client(client, username):
    print(f"🟢 {username} connected")

    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                break

            print(f"📩 {username}: {message}")

            # Save message
            save_message(username, message)

            # Send user message
            full_message = f"{username}: {message}"
            broadcast(full_message.encode())

            # 🤖 AUTO REPLY
            reply = get_auto_reply(message)
            bot_message = f"🤖 Bot: {reply}"

            broadcast(bot_message.encode())

        except Exception as e:
            print("❌ Error:", e)
            break

    remove_client(client)

# ---------------- LOGIN ----------------
def authenticate(client):
    try:
        client.send("LOGIN".encode())
        data = client.recv(1024).decode()

        print("🔐 Login:", data)

        if "," not in data:
            client.send("FAIL".encode())
            return None

        username, password = data.split(",", 1)

        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        user = cursor.fetchone()

        if user:
            if user[1] == password:
                client.send("SUCCESS".encode())
                print(f"✅ {username} logged in")
                return username
            else:
                client.send("FAIL".encode())
                return None
        else:
            cursor.execute("INSERT INTO users VALUES (?, ?)", (username, password))
            conn.commit()
            client.send("REGISTERED".encode())
            print(f"🆕 New user: {username}")
            return username

    except Exception as e:
        print("❌ Auth error:", e)
        return None

def send_old_messages(client):
    cursor.execute("SELECT * FROM messages")
    rows = cursor.fetchall()

    for row in rows:
        try:
            client.send(f"{row[0]}: {row[1]}".encode())
        except:
            pass

# ---------------- MAIN ----------------
def receive():
    while True:
        print("⏳ Waiting for connection...")
        client, addr = server.accept()
        print("🔗 Connected:", addr)

        username = authenticate(client)

        if username:
            clients.append(client)
            usernames.append(username)

            send_old_messages(client)
            broadcast(f"{username} joined chat".encode())

            thread = threading.Thread(target=handle_client, args=(client, username))
            thread.start()
        else:
            client.close()

receive()