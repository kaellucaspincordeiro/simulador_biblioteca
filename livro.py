import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# --- BANCO DE DADOS ---
def conectar():
    conn = sqlite3.connect("atividade_biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livro (
            id_livro INTEGER PRIMARY KEY AUTOINCREMENT, 
            nome_livro VARCHAR(100) NOT NULL,
            status VARCHAR(50) NOT NULL,
            id_editora INTEGER,
            id_categoria INTEGER,
            autor VARCHAR(100) NOT NULL,
            CONSTRAINT fk_livro_editora FOREIGN KEY (id_editora) REFERENCES editora (id_editora),
            CONSTRAINT fk_livro_categoria FOREIGN KEY (id_categoria) REFERENCES categoria (id_categoria)
            
        )
    """)
    conn.commit()
    return conn

# --- LÓGICA DAS TELAS ---
    
def abrir_cadastro_livro(parent, id_livro=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Editar Livro" if id_livro else "Cadastrar Livro")
    janela_cad.geometry("350x600")
    
    tk.Label(janela_cad, text="Nome do Livro:", font=("Arial", 10)).pack(pady=10)
    ent_nome = tk.Entry(janela_cad, width=30)
    ent_nome.pack(pady=5)

    tk.Label(janela_cad, text="Status:", font=("Arial", 10)).pack(pady=10)
    ent_status = tk.Entry(janela_cad, width=30)
    ent_status.pack(pady=5)

    def obter_editoras():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_editora, nome_editora FROM editora")
        dados = cursor.fetchall()
        conn.close()
        return dados
 
# Campo: Seleção de Categoria (Combobox)
    tk.Label(janela_cad, text="Selecione a Editora:").pack(pady=(15, 5))
   
    # Buscamos as categorias do banco
    lista_editoras = obter_editoras() 
   
    # Criamos uma lista apenas com os nomes para exibir no Combobox
    nomes_editoras = [c[1] for c in lista_editoras]
   
    combo_editora = ttk.Combobox(janela_cad, values=nomes_editoras, width=32, state="readonly")
    combo_editora.pack()


    def obter_categorias():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_categoria, nome_categoria FROM categoria")
        dados = cursor.fetchall()
        conn.close()
        return dados
    
 
# Campo: Seleção de Categoria (Combobox)
    tk.Label(janela_cad, text="Selecione a Categoria:").pack(pady=(15, 5))
   
    # Buscamos as categorias do banco
    lista_categorias = obter_categorias() # Formato: [(1, 'Eletrônicos'), (2, 'Móveis')]
   
    # Criamos uma lista apenas com os nomes para exibir no Combobox
    nomes_categorias = [c[1] for c in lista_categorias]
   
    combo_categoria = ttk.Combobox(janela_cad, values=nomes_categorias, width=32, state="readonly")
    combo_categoria.pack()

    tk.Label(janela_cad, text="Autor:", font=("Arial", 10)).pack(pady=10)
    ent_autor = tk.Entry(janela_cad, width=30)
    ent_autor.pack(pady=5)

    mapeamento_editora = {nomes_editoras: id_editora for id_editora, nomes_editoras in lista_editoras}
    nomes_editoras = list(mapeamento_editora.keys())

    mapeamento_categoria = {nomes_categorias: id_categoria for id_categoria, nomes_categorias in lista_categorias}
    nomes_categorias = list(mapeamento_categoria.keys())

    def obter_id_editora():
        nome_selecionado = combo_editora.get()
        if nome_selecionado:
            # Buscamos o ID no dicionário usando o nome que está no combo
            id_final = mapeamento_editora[nome_selecionado]
            return id_final
        return None
 
    id_para_sql = obter_id_editora()

    def obter_id_categoria():
        nome_selecionado = combo_categoria.get()
        if nome_selecionado:
            # Buscamos o ID no dicionário usando o nome que está no combo
            id_final = mapeamento_categoria[nome_selecionado]
            return id_final
        return None
 
    id_para_sql = obter_id_categoria()

    # Se for EDIÇÃO, preenche o campo com o nome atual
    if id_livro:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome_livro, status, id_editora, id_categoria, autor FROM livro WHERE id_livro = ?", (id_livro,))
        resultado = cursor.fetchone()
        if resultado:
            ent_nome.insert(0, resultado[0])
            ent_status.insert(1, resultado[1])
            ent_autor.insert(2, resultado[2])
        conn.close()
    
    def salvar():
        nome = ent_nome.get()
        status = ent_status.get()
        editora = obter_id_editora()
        categoria = obter_id_categoria()
        autor = ent_autor.get()

        condicao_livro = (
            not nome.strip() 
            and not status.strip() 
            and not editora.strip() 
            and not categoria.strip() 
            and not autor.strip()
        )

        if condicao_livro:
            messagebox.showwarning("Aviso", "O nome não pode estar vazio.")
            return

        conn = conectar()
        cursor = conn.cursor()


        if id_livro:
            # Lógica de Atualização
            cursor.execute("UPDATE livro SET nome_livro = ?, status = ?, id_editora = ?, id_categoria = ?, autor = ? WHERE id_livro = ?", (nome, status, editora, categoria, autor, id_livro))
            mensagem = "Livro atualizado com sucesso!"
        else:
            # Lógica de Inserção
            cursor.execute("INSERT INTO livro (nome_livro, status, id_editora, id_categoria, autor) VALUES (?, ?, ?, ?, ?)", (nome, status, editora, categoria, autor))
            mensagem = "Livro cadastrado com sucesso!"
            
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    btn_texto = "Atualizar" if id_livro else "Salvar"
    btn_cor = "#0011ff" if id_livro else "lightgreen"
    cor_texto = "#ffffff"
    
    tk.Button(janela_cad, text=btn_texto, command=salvar, bg=btn_cor).pack(pady=20)

def abrir_consulta_livro(parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar Livros")
    janela_con.geometry("1000x480") 

    # 1. Tabela (Treeview)
    colunas = ("ID", "Nome do Livro", "Status", "ID Editora", "ID Categoria", "Autor")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text="ID")
    tabela.heading("Nome do Livro", text="Nome do Livro")
    tabela.heading("Status", text="Status")
    tabela.heading("ID Editora", text="ID Editora")
    tabela.heading("ID Categoria", text="ID Categoria")
    tabela.heading("Autor", text="Autor")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione uma editora na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_book = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro_livro(parent, id_livro=id_book)
        janela_con.destroy() 

    def executar_exclusao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione um livro na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_book = valores[0]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM cliente WHERE id_cliente = ?",
            (id_book,)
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
    cursor.execute("SELECT * FROM livro")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()