import tkinter as tk
from tkinter import ttk, messagebox
import categoria, editora, cliente, livro, emprestimo, multa, backup

# --- MENU PRINCIPAL (ROOT) ---
root = tk.Tk()
root.title("Menu Principal - Sistema de Biblioteca")
root.geometry("400x190")

# 1. Criar a barra de menu principal
barra_menu = tk.Menu(root)

# 2. Criar o menu "Categorias"
menu_categorias = tk.Menu(barra_menu, tearoff=0)
# Adicionando as opções dentro do menu Categorias
menu_categorias.add_command(label="Cadastrar categoria", command=lambda: categoria.abrir_cadastro_categoria(root))
menu_categorias.add_command(label="Consultar categorias", command=lambda: categoria.abrir_consulta_categoria(root))

menu_editoras = tk.Menu(barra_menu, tearoff=0)
menu_editoras.add_command(label="Cadastrar editora", command=lambda: editora.abrir_cadastro_editora(root))
menu_editoras.add_command(label="Consultar editoras", command=lambda: editora.abrir_consulta_editora(root))

menu_clientes = tk.Menu(barra_menu, tearoff=0)
menu_clientes.add_command(label="Cadastrar cliente", command=lambda: cliente.abrir_cadastro_cliente(root))
menu_clientes.add_command(label="Consultar clientes", command=lambda: cliente.abrir_consulta_cliente(root))

menu_livros = tk.Menu(barra_menu, tearoff=0)
menu_livros.add_command(label="Cadastrar livro", command=lambda: livro.abrir_cadastro_livro(root))
menu_livros.add_command(label="Consultar livros", command=lambda: livro.abrir_consulta_livro(root))

menu_emprestimos = tk.Menu(barra_menu, tearoff=0)
menu_emprestimos.add_command(label="Cadastrar empréstimo", command=lambda: emprestimo.abrir_cadastro_emprestimo(root))
menu_emprestimos.add_command(label="Consultar empréstimos", command=lambda: emprestimo.abrir_consulta_emprestimo(root))

menu_multas = tk.Menu(barra_menu, tearoff=0)
menu_multas.add_command(label="Cadastrar multa", command=lambda: multa.abrir_cadastro_multa(root))
menu_multas.add_command(label="Consultar multas", command=lambda: multa.abrir_consulta_multa(root))

# 3. Adicionar o menu Categorias à barra principal
barra_menu.add_cascade(label="Categorias", menu=menu_categorias)
barra_menu.add_cascade(label="Editoras", menu=menu_editoras)
barra_menu.add_cascade(label="Clientes", menu=menu_clientes)
barra_menu.add_cascade(label="Livros", menu=menu_livros)
barra_menu.add_cascade(label="Empréstimos", menu=menu_emprestimos)
barra_menu.add_cascade(label="Multas", menu=menu_multas)

# 5. Configurar a janela para usar esta barra de menu
root.config(menu=barra_menu)

tk.Label(root, text="GERENCIADOR BIBLIOTECA", font=("Arial", 14, "bold")).pack(pady=10)

""""
btn_cadastrar = tk.Button(root, text="NOVA CATEGORIA", width=25, height=2, 
                          command=lambda:categoria.abrir_cadastro_categoria(root), bg="#e1e1e1")
btn_cadastrar.pack(pady=10)

btn_cadastrar = tk.Button(root, text="NOVA EDITORA", width=25, height=2, 
                          command=lambda:editora.abrir_cadastro_editora(root), bg="#e1e1e1")
btn_cadastrar.pack(pady=10)

btn_cadastrar = tk.Button(root, text="NOVO CLIENTE", width=25, height=2, 
                          command=lambda:cliente.abrir_cadastro_cliente(root), bg="#e1e1e1")
btn_cadastrar.pack(pady=10)

btn_cadastrar_livro = tk.Button(root, text="NOVO LIVRO", width=25, height=2, 
                          command=lambda:livro.abrir_cadastro_livro(root), bg="#e1e1e1")
btn_cadastrar_livro.pack(pady=10)
"""

"""
# O lambda cria um "adiamento". A função só roda no clique.
btn_consultar = tk.Button(
    root, 
    text="CONSULTAR CATEGORIAS",
    width=25, 
    height=2, 
    command=lambda: categoria.abrir_consulta_categoria(root), 
    bg="#e1e1e1"
)
btn_consultar.pack(pady=10)

btn_consultar = tk.Button(
    root, 
    text="CONSULTAR EDITORAS",
    width=25, 
    height=2, 
    command=lambda: editora.abrir_consulta_editora(root), 
    bg="#e1e1e1"
)
btn_consultar.pack(pady=10)

btn_consultar = tk.Button(
    root, 
    text="CONSULTAR CLIENTES",
    width=25, 
    height=2, 
    command=lambda: cliente.abrir_consulta_cliente(root), 
    bg="#e1e1e1"
)
btn_consultar.pack(pady=10)

btn_consultar = tk.Button(
    root, 
    text="CONSULTAR LIVROS",
    width=25, 
    height=2, 
    command=lambda: livro.abrir_consulta_livro(root), 
    bg="#e1e1e1"
)
btn_consultar.pack(pady=10)
"""

btn_sair = tk.Button(root, text="REALIZAR BACKUP", width=25, 
                     command=lambda: backup.realizar_backup('atividade_biblioteca.db', 
                     f'backup_biblioteca {backup.data_atual}.db'))
btn_sair.pack(pady=20)
btn_sair = tk.Button(root, text="SAIR", width=25, command=root.quit, fg="red")
btn_sair.pack(pady=20)

root.mainloop()