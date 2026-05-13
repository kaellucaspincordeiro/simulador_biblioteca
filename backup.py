import sqlite3
import datetime
from tkinter import ttk, messagebox 

def realizar_backup(db_origem, db_destino):

    conn_origem = None
    conn_destino = None

    try:
        # Conecta ao banco de dados principal (origem)
        conn_origem = sqlite3.connect(db_origem)
        # Conecta (ou cria) o arquivo de backup (destino)
        conn_destino = sqlite3.connect(db_destino)
 
        # Executa o backup
        with conn_destino:
            conn_origem.backup(conn_destino)
        messagebox.showinfo("Sucesso", "Backup concluído com sucesso")
 
    except sqlite3.Error as e:
        messagebox.showerror("Erro", "Erro ao realizar backup")
    finally:
        if conn_origem:
            conn_origem.close()
        if conn_destino:
            conn_destino.close()
 
# Exemplo de uso
#realizar_backup('atividade_biblioteca.db', 'backup_biblioteca.db')

data_atual = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#nome_backup = f"backup_sistema_{data_atual}.db"
# Use este nome no destino do backup