import socket
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import tkinter as tk
from tkinter import messagebox

PROXY_IPv6 = "::1"
PROXY_PORT = 8080

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

def conectar_proxy():
    try:
        s = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
        s.connect((PROXY_IPv6, PROXY_PORT))
        resposta = s.recv(1024).decode()
        print("PROXY:", resposta)
        s.close()
        return True
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao conectar ao Proxy:\n{e}")
        return False

def enviar_email():
    remetente = entry_email.get()
    senha = entry_senha.get()
    destinatario = entry_destinatario.get()
    assunto = entry_assunto.get()
    mensagem_texto = caixa_msg.get("1.0", tk.END)

    if not (remetente and senha and destinatario and assunto and mensagem_texto.strip()):
        messagebox.showwarning("Aviso", "Preencha todos os campos.")
        return

    if not conectar_proxy():
        return

    msg = MIMEMultipart()
    msg["From"] = remetente
    msg["To"] = destinatario
    msg["Subject"] = assunto
    msg.attach(MIMEText(mensagem_texto, "plain"))

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls(context=context)
            server.login(remetente, senha)
            server.send_message(msg)

        messagebox.showinfo("Sucesso", "💗 E-mail enviado com sucesso!")

    except Exception as e:
        messagebox.showerror("Erro", str(e))


#INTERFACE
janela = tk.Tk()
janela.title("Sistema de E-mail • Proxy IPv6")
janela.geometry("760x620")
janela.minsize(680, 560)
janela.configure(bg="#f8dce2")

janela.grid_rowconfigure(0, weight=1)
janela.grid_columnconfigure(0, weight=1)


container = tk.Frame(janela, bg="#f6d4db")
container.pack(expand=True, fill="both")
container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)

card = tk.Frame(container, bg="#ffffff", bd=0, relief="flat")
card.place(relx=0.5, rely=0.5, anchor="center", width=620, height=540)
card.grid_columnconfigure(1, weight=1)
card.grid_rowconfigure(6, weight=1)

icone = tk.Canvas(card, width=80, height=80, bg="#ffffff", highlightthickness=0)
icone.place(relx=0.5, x=-40, y=20)
icone.create_oval(5,5,75,75, fill="#f2a7bb", outline="#f2a7bb")
icone.create_text(40,40, text="@", fill="white", font=("Segoe UI", 24, "bold"))

titulo = tk.Label(
    card,
    text="Sistema de E-mail • Proxy IPv6",
    bg="#ffffff",
    fg="#b84b6c",
    font=("Segoe UI", 16, "bold")
)
titulo.place(relx=0.5, y=115, anchor="center")

label_style = {
    "bg": "#ffffff",
    "fg": "#b84b6c",
    "font": ("Segoe UI", 10, "bold")
}

entry_style = {
    "bg": "#ffffff",
    "fg": "#b84b6c",
    "insertbackground": "#b84b6c",
    "relief": "flat",
    "highlightthickness": 1,
    "highlightbackground": "#f3b6c7",
    "highlightcolor": "#f18aac",
    "font": ("Segoe UI", 10)
}

tk.Label(card, text="Seu e-mail:", **label_style).grid(row=0, column=0, sticky="w", padx=40, pady=(160,8))
entry_email = tk.Entry(card, **entry_style)
entry_email.grid(row=0, column=1, padx=20, pady=(160,8), sticky="ew")

tk.Label(card, text="Senha de aplicativo:", **label_style).grid(row=1, column=0, sticky="w", padx=40, pady=8)
entry_senha = tk.Entry(card, show="*", **entry_style)
entry_senha.grid(row=1, column=1, padx=20, pady=8, sticky="ew")

tk.Label(card, text="Destinatário:", **label_style).grid(row=2, column=0, sticky="w", padx=40, pady=8)
entry_destinatario = tk.Entry(card, **entry_style)
entry_destinatario.grid(row=2, column=1, padx=20, pady=8, sticky="ew")

tk.Label(card, text="Assunto:", **label_style).grid(row=3, column=0, sticky="w", padx=40, pady=8)
entry_assunto = tk.Entry(card, **entry_style)
entry_assunto.grid(row=3, column=1, padx=20, pady=8, sticky="ew")

tk.Label(card, text="Mensagem:", **label_style).grid(row=4, column=0, sticky="nw", padx=40, pady=8)

caixa_msg = tk.Text(
    card,
    height=6,
    bg="#ffffff",
    fg="#b84b6c",
    insertbackground="#b84b6c",
    relief="flat",
    highlightthickness=1,
    highlightbackground="#f3b6c7",
    highlightcolor="#f18aac",
    font=("Segoe UI", 10)
)
caixa_msg.grid(row=4, column=1, padx=20, pady=8, sticky="nsew")

def on_enter(e):
    btn_enviar["background"] = "#e2799c"

def on_leave(e):
    btn_enviar["background"] = "#f08bad"

btn_enviar = tk.Button(
    card,
    text="💌 Enviar E-mail (IPv6)",
    command=enviar_email,
    bg="#f08bad",
    fg="#ffffff",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=10
)

btn_enviar.grid(row=5, column=0, columnspan=2, pady=20)

btn_enviar.bind("<Enter>", on_enter)
btn_enviar.bind("<Leave>", on_leave)

janela.mainloop()
