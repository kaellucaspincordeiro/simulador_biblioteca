import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# --- BANCO DE DADOS ---
def conectar():
    conn = sqlite3.connect("atividade_biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS multas (
            id_multa INTEGER PRIMARY KEY AUTOINCREMENT, 
            nome_multa VARCHAR(100) NOT NULL,
            id_emprestimo INTEGER,
            CONSTRAINT fk_multa_emprestimo FOREIGN KEY (id_emprestimo) REFERENCES emprestimo (id_emprestimo) 
        )
    """)
    conn.commit()
    return conn

# --- LÓGICA DAS TELAS ---
    
def abrir_cadastro_multa(parent, id_multa=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Editar Multa" if id_multa else "Cadastrar Multa")
    janela_cad.geometry("350x600")
    
    tk.Label(janela_cad, text="Nome da Multa:", font=("Arial", 10)).pack(pady=10)
    ent_nome = tk.Entry(janela_cad, width=30)
    ent_nome.pack(pady=5)

    def obter_emprestimos():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_emprestimo, nome_emprestimo FROM emprestimo")
        dados = cursor.fetchall()
        conn.close()
        return dados
 
# Campo: Seleção de Categoria (Combobox)
    tk.Label(janela_cad, text="Selecione um Empréstimo:").pack(pady=(15, 5))
   
    # Buscamos as categorias do banco
    lista_emprestimos = obter_emprestimos() 
   
    # Criamos uma lista apenas com os nomes para exibir no Combobox
    nomes_emprestimos = [c[1] for c in lista_emprestimos]
   
    combo_emprestimos = ttk.Combobox(janela_cad, values=nomes_emprestimos, width=32, state="readonly")
    combo_emprestimos.pack()


    mapeamento_emprestimos = {nomes_emprestimos: id_emprestimo for id_emprestimo, nomes_emprestimos in lista_emprestimos}
    nomes_emprestimos = list(mapeamento_emprestimos.keys())

    def obter_id_emprestimo():
        nome_selecionado = combo_emprestimos.get()
        if nome_selecionado:
            # Buscamos o ID no dicionário usando o nome que está no combo
            id_final = mapeamento_emprestimos[nome_selecionado]
            return id_final
        return None

    # Se for EDIÇÃO, preenche o campo com o nome atual
    if id_multa:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome_multa, id_emprestimo FROM multas WHERE id_multa = ?", (id_multa,))
        resultado = cursor.fetchone()
        if resultado:
            ent_nome.insert(0, resultado[0])
        conn.close()
    
    def salvar():
        nome = ent_nome.get()
        emprestimo = obter_id_emprestimo()

        condicao_multa = (
            not nome.strip() 
            and not emprestimo.strip()
        )

        if condicao_multa:
            messagebox.showwarning("Aviso", "O nome não pode estar vazio.")
            return

        conn = conectar()
        cursor = conn.cursor()


        if id_multa:
            # Lógica de Atualização
            cursor.execute("UPDATE multas SET nome_multa = ?, id_emprestimo = ? WHERE id_multa = ?", (nome, emprestimo, id_multa))
            mensagem = "Multa atualizada com sucesso!"
        else:
            # Lógica de Inserção
            cursor.execute("INSERT INTO multas (nome_multa, id_emprestimo) VALUES (?, ?)", (nome, emprestimo))
            mensagem = "Multa cadastrada com sucesso!"
            
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    btn_texto = "Atualizar" if id_multa else "Salvar"
    btn_cor = "#0011ff" if id_multa else "lightgreen"
    cor_texto = "#ffffff"
    
    tk.Button(janela_cad, text=btn_texto, command=salvar, bg=btn_cor).pack(pady=20)

def abrir_consulta_multa(parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar Multas")
    janela_con.geometry("1000x480") 

    # 1. Tabela (Treeview)
    colunas = ("ID", "Nome da Multa", "ID Empréstimo")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text="ID")
    tabela.heading("Nome da Multa", text="Nome da Multa")
    tabela.heading("ID Empréstimo", text="ID Empréstimo")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione uma multa na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_mul = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro_multa(parent, id_multa=id_mul)
        janela_con.destroy() 

    def executar_exclusao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione um livro na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_mul = valores[0]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM multas WHERE id_multa = ?",
            (id_mul,)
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
    cursor.execute("SELECT * FROM multas")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()