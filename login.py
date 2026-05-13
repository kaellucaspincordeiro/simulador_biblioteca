import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

def conectar():
    conn = sqlite3.connect("atividade_biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id_user INTEGER PRIMARY KEY AUTOINCREMENT,
            login VARCHAR(100) NOT NULL, 
            nome_user VARCHAR(100) NOT NULL,
            senha VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    return conn

def logar():
    
    conn = conectar()
    cursor = conn.cursor()

    login = ent_login.get().strip()
    senha = ent_senha.get().strip()

    if login == "" and senha == "":
        conn.close()
        return
    
    cursor.execute("SELECT nome_user FROM user WHERE login = ? AND senha = ?", (login, senha))

    usuario_login = cursor.fetchone()
    conn.close()

    if usuario_login:
        messagebox.showinfo("Logado com sucesso!")
        janela_cad.destroy()
        import principal
            
    else:
        messagebox.showwarning("Senha Incorreta! Digite novamente")
        ent_login.delete(0, tk.END)
        ent_senha.delete(0, tk.END)

janela_cad = tk.Tk()
janela_cad.title("Tela de Login")
janela_cad.geometry("350x350")
    
tk.Label(janela_cad, text="Login:", font=("Arial", 10)).pack(pady=10)
ent_login = tk.Entry(janela_cad, width=30)
ent_login.pack(pady=5)

tk.Label(janela_cad, text="Senha:", font=("Arial", 10)).pack(pady=10)
ent_senha = tk.Entry(janela_cad, width=30)
ent_senha.pack(pady=5)

btn_texto = "Entrar"
btn_cor = "lightgreen"
cor_texto = "#ffffff"
    
tk.Button(janela_cad, text=btn_texto, command=logar, bg=btn_cor).pack(pady=20)

janela_cad.mainloop()
    

