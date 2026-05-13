import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# --- BANCO DE DADOS ---
def conectar():
    conn = sqlite3.connect("atividade_biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categoria (
            id_editora INTEGER PRIMARY KEY AUTOINCREMENT, 
            nome_editora VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    return conn

# --- LÓGICA DAS TELAS ---

def abrir_cadastro_editora(parent, id_editora=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Editar Editora" if id_editora else "Cadastrar Editora")
    janela_cad.geometry("350x200")
    
    tk.Label(janela_cad, text="Nome da Editora:", font=("Arial", 10)).pack(pady=10)
    ent_nome = tk.Entry(janela_cad, width=30)
    ent_nome.pack(pady=5)

    # Se for EDIÇÃO, preenche o campo com o nome atual
    if id_editora:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome_editora FROM editora WHERE id_editora = ?", (id_editora,))
        resultado = cursor.fetchone()
        if resultado:
            ent_nome.insert(0, resultado[0])
        conn.close()
    
    def salvar():
        nome = ent_nome.get()
        if not nome.strip():
            messagebox.showwarning("Aviso", "O nome não pode estar vazio.")
            return

        conn = conectar()
        cursor = conn.cursor()
        
        if id_editora:
            # Lógica de Atualização
            cursor.execute("UPDATE editora SET nome_editora = ? WHERE id_editora = ?", (nome, id_editora))
            mensagem = "Editora atualizada com sucesso!"
        else:
            # Lógica de Inserção
            cursor.execute("INSERT INTO editora (nome_editora) VALUES (?)", (nome,))
            mensagem = "Editora cadastrada com sucesso!"
            
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    btn_texto = "Atualizar" if id_editora else "Salvar"
    btn_cor = "#0011ff" if id_editora else "lightgreen"
    cor_texto = "#ffffff"
    
    tk.Button(janela_cad, text=btn_texto, command=salvar, bg=btn_cor).pack(pady=20)

def abrir_consulta_editora(parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar Editoras")
    janela_con.geometry("500x480") 

    # 1. Tabela (Treeview)
    colunas = ("ID", "Nome da Editora")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text="ID")
    tabela.heading("Nome da Editora", text="Nome da Editora")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione uma editora na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_edi = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro_editora(parent, id_editora=id_edi)
        janela_con.destroy() 

    def executar_exclusao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione uma editora na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_edi = valores[0]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM editora WHERE id_editora = ?",
            (id_edi,)
        )

        conn.commit()
        conn.close()

        tabela.delete(item_selecionado)

    # 3. Botões de Ação
    frame_botoes = tk.Frame(janela_con)
    frame_botoes.pack(pady=10)

    btn_editar = tk.Button(
        frame_botoes, 
        text="Atualizar", 
        command=executar_edicao,
        bg="#0011ff",
        font=("Arial", 10, "bold"),
        fg='#ffffff',
        width=20
    )
    btn_editar.pack(side="left", padx=5)

    btn_excluir = tk.Button(
        frame_botoes, 
        text="Excluir", 
        command=executar_exclusao,
        bg="#ff0000",
        font=("Arial", 10, "bold"),
        fg='#ffffff',
        width=20
    )
    btn_excluir.pack(side="left", padx=5)

    # 4. Buscar dados iniciais
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM editora")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()