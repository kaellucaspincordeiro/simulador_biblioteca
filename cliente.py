import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# --- BANCO DE DADOS ---
def conectar():
    conn = sqlite3.connect("atividade_biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cliente (
            id_cliente INTEGER PRIMARY KEY AUTOINCREMENT, 
            nome_cliente VARCHAR(100) NOT NULL,
            telefone VARCHAR(50),
            endereco VARCHAR(50) NOT NULL,
            cpf VARCHAR(50) NOT NULL
        )
    """)
    conn.commit()
    return conn

# --- LÓGICA DAS TELAS ---

def abrir_cadastro_cliente(parent, id_cliente=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Editar Cliente" if id_cliente else "Cadastrar Cliente")
    janela_cad.geometry("350x450")
    
    tk.Label(janela_cad, text="Nome do Cliente:", font=("Arial", 10)).pack(pady=10)
    ent_nome = tk.Entry(janela_cad, width=30)
    ent_nome.pack(pady=5)
    tk.Label(janela_cad, text="Telefone:", font=("Arial", 10)).pack(pady=10)
    ent_telefone = tk.Entry(janela_cad, width=30)
    ent_telefone.pack(pady=5)
    tk.Label(janela_cad, text="Endereço:", font=("Arial", 10)).pack(pady=10)
    ent_endereco = tk.Entry(janela_cad, width=30)
    ent_endereco.pack(pady=5)
    tk.Label(janela_cad, text="CPF:", font=("Arial", 10)).pack(pady=10)
    ent_cpf = tk.Entry(janela_cad, width=30)
    ent_cpf.pack(pady=5)

    # Se for EDIÇÃO, preenche o campo com o nome atual
    if id_cliente:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome_cliente, telefone, endereco, cpf FROM cliente WHERE id_cliente = ?", (id_cliente))
        resultado = cursor.fetchone()
        if resultado:
            ent_nome.insert(0, resultado[0])
            ent_telefone.insert(1, resultado[1])
            ent_endereco.insert(2, resultado[2])
            ent_cpf.insert(3, resultado[3])
        conn.close()
    
    def salvar():
        nome = ent_nome.get()
        telefone = ent_telefone.get()
        endereco = ent_endereco.get()
        cpf = ent_cpf.get()

        condicao_cliente = (
            not nome.strip() 
            and not telefone.strip() 
            and not endereco.strip() 
            and not cpf.strip()
        )

        if condicao_cliente:
            messagebox.showwarning("Aviso", "O nome não pode estar vazio.")
            return

        conn = conectar()
        cursor = conn.cursor()
        
        if id_cliente:
            # Lógica de Atualização
            cursor.execute("UPDATE cliente SET nome_cliente = ?, telefone = ?, endereco = ?, cpf = ? WHERE id_cliente = ?", (nome, telefone, endereco, cpf, id_cliente))
            mensagem = "Cliente atualizado com sucesso!"
        else:
            # Lógica de Inserção
            cursor.execute("INSERT INTO cliente (nome_cliente, telefone, endereco, cpf) VALUES (?, ?, ?, ?)", (nome, telefone, endereco, cpf))
            mensagem = "Cliente cadastrado com sucesso!"
            
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    btn_texto = "Atualizar" if id_cliente else "Salvar"
    btn_cor = "#0011ff" if id_cliente else "lightgreen"
    cor_texto = "#ffffff"
    
    tk.Button(janela_cad, text=btn_texto, command=salvar, bg=btn_cor).pack(pady=20)

def abrir_consulta_cliente(parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar Editoras")
    janela_con.geometry("1000x480") 

    # 1. Tabela (Treeview)
    colunas = ("ID", "Nome do Cliente", "Telefone", "Endereço", "CPF")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text="ID")
    tabela.heading("Nome do Cliente", text="Nome do Cliente")
    tabela.heading("Telefone", text="Telefone")
    tabela.heading("Endereço", text="Endereço")
    tabela.heading("CPF", text="CPF")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione uma editora na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_cli = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro_cliente(parent, id_cliente=id_cli)
        janela_con.destroy()

    def executar_exclusao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione um cliente na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_cli = valores[0]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM cliente WHERE id_cliente = ?",
            (id_cli,)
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
    cursor.execute("SELECT * FROM cliente")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()