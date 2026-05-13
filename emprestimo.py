import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# --- BANCO DE DADOS ---
def conectar():
    conn = sqlite3.connect("atividade_biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emprestimo (
            id_emprestimo INTEGER PRIMARY KEY AUTOINCREMENT, 
            nome_emprestimo VARCHAR(100) NOT NULL,
            id_cliente INTEGER,
            id_livro INTEGER,
            data_emprestimo VARCHAR(50),
            data_devolucao VARCHAR(50),
            CONSTRAINT fk_emprestimo_cliente FOREIGN KEY (id_cliente) REFERENCES cliente (id_cliente),
            CONSTRAINT fk_emprestimo_cliente FOREIGN KEY (id_livro) REFERENCES livro (id_livro)
            
        )
    """)
    conn.commit()
    return conn

# --- LÓGICA DAS TELAS ---
    
def abrir_cadastro_emprestimo(parent, id_emprestimo=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Editar Emprestimo" if id_emprestimo else "Cadastrar Emprestimo")
    janela_cad.geometry("450x850")
    
    tk.Label(janela_cad, text="Nome do Empréstimo:", font=("Arial", 10)).pack(pady=10)
    ent_nome = tk.Entry(janela_cad, width=30)
    ent_nome.pack(pady=5)

    def obter_clientes():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_cliente, nome_cliente FROM cliente")
        dados = cursor.fetchall()
        conn.close()
        return dados
 
# Campo: Seleção de Categoria (Combobox)
    tk.Label(janela_cad, text="Selecione o Cliente:").pack(pady=(15, 5))
   
    # Buscamos as categorias do banco
    lista_clientes = obter_clientes() 
   
    # Criamos uma lista apenas com os nomes para exibir no Combobox
    nomes_clientes = [c[1] for c in lista_clientes]
   
    combo_cliente = ttk.Combobox(janela_cad, values=nomes_clientes, width=32, state="readonly")
    combo_cliente.pack()

    def obter_livros():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_livro, nome_livro FROM livro")
        dados = cursor.fetchall()
        conn.close()
        return dados
    
 
# Campo: Seleção de Categoria (Combobox)
    tk.Label(janela_cad, text="Selecione o Livro:").pack(pady=(15, 5))
   
    # Buscamos as categorias do banco
    lista_livros = obter_livros() # Formato: [(1, 'Eletrônicos'), (2, 'Móveis')]
   
    # Criamos uma lista apenas com os nomes para exibir no Combobox
    nomes_livros = [c[1] for c in lista_livros]
   
    combo_livros = ttk.Combobox(janela_cad, values=nomes_livros, width=32, state="readonly")
    combo_livros.pack()

    tk.Label(janela_cad, text="Data do Empréstimo:", font=("Arial", 10)).pack(pady=10)
    ent_emprestimo = tk.Entry(janela_cad, width=30)
    ent_emprestimo.pack(pady=5)

    tk.Label(janela_cad, text="Data da Devolução:", font=("Arial", 10)).pack(pady=10)
    ent_devolucao = tk.Entry(janela_cad, width=30)
    ent_devolucao.pack(pady=5)

    mapeamento_cliente = {nomes_clientes: id_cliente for id_cliente, nomes_clientes in lista_clientes}
    nomes_clientes = list(mapeamento_cliente.keys())

    mapeamento_livro = {nomes_livros: id_livro for id_livro, nomes_livros in lista_livros}
    nomes_livros = list(mapeamento_livro.keys())

    def obter_id_cliente():
        nome_selecionado = combo_cliente.get()
        if nome_selecionado:
            # Buscamos o ID no dicionário usando o nome que está no combo
            id_final = mapeamento_cliente[nome_selecionado]
            return id_final
        return None
 
    id_para_sql = obter_id_cliente()

    def obter_id_livro():
        nome_selecionado = combo_livros.get()
        if nome_selecionado:
            # Buscamos o ID no dicionário usando o nome que está no combo
            id_final = mapeamento_livro[nome_selecionado]
            return id_final
        return None
 
    id_para_sql = obter_id_livro()

    # Se for EDIÇÃO, preenche o campo com o nome atual
    if id_emprestimo:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome_emprestimo, id_cliente, id_livro, data_emprestimo, data_devolucao FROM emprestimo WHERE id_emprestimo = ?", (id_emprestimo,))
        resultado = cursor.fetchone()
        if resultado:
            ent_nome.insert(0, resultado[0])
            ent_emprestimo.insert(1, resultado[1])
            ent_devolucao.insert(2, resultado[2])
        conn.close()
        

    def salvar():
        nome = ent_nome.get()
        cliente = obter_id_cliente()
        livro = obter_id_livro()
        data_emprestimo = ent_emprestimo.get()
        data_devolucao = ent_devolucao.get()

        condicao_emprestimo = (
            not nome.strip() 
            and not cliente.strip() 
            and not livro.strip()
            and not data_emprestimo.datetime.strftime("%Y-%m-%d")
            and not data_devolucao.datetime.strftime("%Y-%m-%d")
        )

        if condicao_emprestimo:
            messagebox.showwarning("Aviso", "O nome não pode estar vazio.")
            return

        conn = conectar()
        cursor = conn.cursor()


        if id_emprestimo:
            # Lógica de Atualização
            cursor.execute("UPDATE emprestimo SET nome_emprestimo = ?, id_cliente = ?, id_livro = ?, data_emprestimo = ?, data_devolucao = ? WHERE id_emprestimo = ?", (nome, cliente, livro, data_emprestimo, data_devolucao, id_emprestimo))
            mensagem = "Empréstimo atualizado com sucesso!"
        else:
            # Lógica de Inserção
            cursor.execute("INSERT INTO emprestimo (nome_emprestimo, id_cliente, id_livro, data_emprestimo, data_devolucao) VALUES (?, ?, ?, ?, ?)", (nome, cliente, livro, data_emprestimo, data_devolucao))
            mensagem = "Empréstimo cadastrado com sucesso!"
            
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    btn_texto = "Atualizar" if id_emprestimo else "Salvar"
    btn_cor = "#0011ff" if id_emprestimo else "lightgreen"
    cor_texto = "#ffffff"
    
    tk.Button(janela_cad, text=btn_texto, command=salvar, bg=btn_cor).pack(pady=20)

def abrir_consulta_emprestimo(parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar Emprestimos")
    janela_con.geometry("1000x480") 

    # 1. Tabela (Treeview)
    colunas = ("ID", "Nome do Empréstimo", "ID Cliente", "ID Livro", "Data do Empréstimo", "Data da Devolução")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text="ID")
    tabela.heading("Nome do Empréstimo", text="Nome do Empréstimo")
    tabela.heading("ID Cliente", text="ID Cliente")
    tabela.heading("ID Livro", text="ID Livro")
    tabela.heading("Data do Empréstimo", text="Data do Empréstimo")
    tabela.heading("Data da Devolução", text="Data da Devolução")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione um empréstimo na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_emp = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro_emprestimo(parent, id_emprestimo=id_emp)
        janela_con.destroy() 

    def executar_exclusao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione um empréstimo na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_emp = valores[0]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM emprestimo WHERE id_emprestimo = ?",
            (id_emp,)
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
    cursor.execute("SELECT * FROM emprestimo")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()