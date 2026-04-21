import socket
import threading
import tkinter as tk
from tkinter import simpledialog, messagebox, scrolledtext

HOST = '127.0.0.1'
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# ---------------- LOGIN ----------------
root = tk.Tk()
root.withdraw()

username = simpledialog.askstring("Login", "Enter Username")
password = simpledialog.askstring("Login", "Enter Password", show="*")

client.recv(1024)  # LOGIN
client.send(f"{username},{password}".encode())

response = client.recv(1024).decode()

if response == "FAIL":
    messagebox.showerror("Error", "Wrong password")
    exit()

elif response == "REGISTERED":
    messagebox.showinfo("Success", "New user registered")

# ---------------- CHAT UI ----------------
chat_window = tk.Toplevel(root)
chat_window.title("Advanced Chat App")

chat_area = scrolledtext.ScrolledText(chat_window)
chat_area.pack(padx=10, pady=10)
chat_area.config(state='disabled')

msg_entry = tk.Entry(chat_window, width=50)
msg_entry.pack(padx=10, pady=10)

def send_message():
    msg = msg_entry.get()
    client.send(msg.encode())
    msg_entry.delete(0, tk.END)

tk.Button(chat_window, text="Send", command=send_message).pack()

def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            chat_area.config(state='normal')
            chat_area.insert(tk.END, msg + "\n")
            chat_area.config(state='disabled')
            chat_area.yview(tk.END)
        except:
            break

threading.Thread(target=receive).start()

root.mainloop()