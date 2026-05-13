CREATE TABLE categoria
 (id_categoria INTEGER PRIMARY KEY AUTOINCREMENT, nome_categoria VARCHAR(100) NOT NULL)
CREATE TABLE cliente
 (id_cliente INTEGER PRIMARY KEY AUTOINCREMENT, nome_cliente VARCHAR(100) NOT NULL, telefone VARCHAR(50), endereco VARCHAR(50) NOT NULL, 
 cpf VARCHAR(50) NOT NULL 
 )
CREATE TABLE editora
 (id_editora INTEGER PRIMARY KEY AUTOINCREMENT,
 nome_editora VARCHAR(100) NOT NULL
 )
CREATE TABLE emprestimo
 (id_emprestimo INTEGER PRIMARY KEY AUTOINCREMENT, nome_emprestimo VARCHAR(100) NOT NULL, id_cliente INT, id_livro INT, data_emprestimo VARCHAR(50), data_devolucao VARCHAR(50),
 CONSTRAINT fk_emprestimo_cliente FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente),
 CONSTRAINT fk_emprestimo_livro FOREIGN KEY (id_livro) REFERENCES livro(id_livro)
 )
CREATE TABLE livro
 (id_livro INTEGER PRIMARY KEY AUTOINCREMENT, nome_livro VARCHAR(100) NOT NULL, status VARCHAR(50) NOT NULL, id_editora INTEGER, id_categoria INTEGER, autor VARCHAR(100) NOT NULL,
 CONSTRAINT fk_livro_editora FOREIGN KEY (id_editora) REFERENCES editora(id_editora),
 CONSTRAINT fk_livro_categoria FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria)
 )
CREATE TABLE multas
 (id_multa INTEGER PRIMARY KEY AUTOINCREMENT, nome_multa VARCHAR(100) NOT NULL, id_emprestimo INTEGER, 
 CONSTRAINT fk_multa_emprestimo FOREIGN KEY (id_emprestimo) REFERENCES emprestimo(id_emprestimo)
 )
 
CREATE TABLE user
(id_user INTEGER PRIMARY KEY AUTOINCREMENT, login VARCHAR(100) NOT NULL, 
nome_user VARCHAR(100) NOT NULL, senha VARCHAR(100) NOT NULL
) 
 
--Nível 1:
--Exercício 1: Total por Categoria: Conte quantos livros existem em cada id_categoria.
SELECT categoria.nome_categoria, COUNT(1) AS total_livros FROM livro
JOIN categoria ON categoria.id_categoria = livro.id_categoria
GROUP BY categoria.id_categoria;

--Exercício 2: Livros por Editora: Agrupe os livros pelo id_editora e mostre o total de títulos.
SELECT editora.nome_editora, COUNT(1) AS total_livros FROM livro
JOIN editora ON editora.id_editora = livro.id_editora
GROUP BY editora.id_editora;

--Exercício 3: Status do Acervo: Conte quantos livros estão em cada status (ex: Disponível, Emprestado).
SELECT livro.status, COUNT(1) AS total_livros FROM livro
GROUP BY livro.status;

--Exercício 4: Produção de Autores: Liste os autores e quantos livros cada um possui cadastrados.
SELECT livro.autor, COUNT(1) AS total_livros FROM livro
GROUP BY livro.autor;

--Exercício 5: Empréstimos por Cliente: Agrupe a tabela emprestimo pelo id_cliente para ver quem mais utiliza a biblioteca.
SELECT cliente.nome_cliente, COUNT(1) AS total_emprestimos FROM emprestimo
JOIN cliente ON emprestimo.id_cliente = cliente.id_cliente
GROUP BY cliente.id_cliente;

--Exercício 6: Volume de Multas: Conte o número de multas agrupadas pelo id_emprestimo.
SELECT multas.id_emprestimo, COUNT(1) AS total_multas FROM multas
GROUP BY multas.id_emprestimo;

--Exercício 7: Clientes por Endereço: Agrupe os clientes pela coluna endereco para ver a distribuição geográfica.
SELECT cliente.endereco, COUNT(1) AS total_clientes FROM cliente
GROUP BY cliente.endereco;

--Exercício 8: Livros mais visados: Conte quantas vezes cada id_livro aparece na tabela de empréstimos.
SELECT livro.id_livro, livro.nome_livro, COUNT(1) AS total_emprestimos FROM emprestimo
JOIN livro ON emprestimo.id_livro = livro.id_livro
GROUP BY livro.id_livro 
ORDER BY total_emprestimos DESC;

--Exercício 9: Editoras com Nomes Longos: Agrupe as editoras por nome e conte quantas existem (para detectar duplicatas).
SELECT editora.nome_editora, COUNT(1) AS total_editoras FROM editora
GROUP BY editora.nome_editora
HAVING COUNT(1) > 1;

--Exercício 10: Categorias Ativas: Liste os nomes das categorias e o total de livros nelas (requer JOIN com categoria).
SELECT categoria.nome_categoria, COUNT(1) AS total_livros FROM livro
INNER JOIN categoria ON livro.id_categoria = categoria.id_categoria
GROUP BY categoria.id_categoria;
  
--Nível 2:
--Exercício 11: Autores Prolíficos: Liste apenas autores que possuem mais de 5 livros no sistema.
SELECT livro.autor, COUNT(1) AS total_livros FROM livro
GROUP BY livro.autor
HAVING COUNT(1) > 5;

--Exercício 12: Clientes VIP: Mostre IDs de clientes que realizaram mais de 10 empréstimos.
SELECT cliente.id_cliente, COUNT(1) AS total_emprestimos FROM cliente
JOIN emprestimo ON cliente.id_cliente = emprestimo.id_cliente
GROUP BY cliente.id_cliente
HAVING COUNT(1) > 10;

--Exercício 13: Editoras Grandes: Liste editoras que têm mais de 20 livros cadastrados.
SELECT editora.nome_editora, COUNT(1) AS livros_cadastrados FROM livro
JOIN editora ON livro.id_editora = editora.id_editora
GROUP BY editora.id_editora
HAVING COUNT(1) > 20;

--Exercício 14: Categorias Populares: Liste categorias que possuem mais de 50 livros.
SELECT categoria.nome_categoria, COUNT(1) AS livros_categorizados FROM livro
JOIN categoria ON livro.id_categoria = categoria.id_categoria
GROUP BY categoria.id_categoria
HAVING COUNT(1) > 50;

--Exercício 15: Multas Recorrentes: Identifique id_emprestimo que gerou mais de uma multa.
SELECT multas.nome_multa, COUNT(1) AS total_multas FROM multas
GROUP BY multas.nome_multa
HAVING COUNT(1) > 1;

--Exercício 16: Títulos com Múltiplas Cópias: Agrupe por nome_livro e mostre apenas os nomes que aparecem mais de uma vez.
SELECT livro.nome_livro, COUNT(1) AS total_nomes FROM livro
GROUP BY livro.nome_livro
HAVING COUNT(1) > 1;

--Exercício 17: Status Crítico: Mostre os status que possuem menos de 3 livros (ex: status "Para Restauro").
SELECT livro.status, COUNT(1) AS status_critico FROM livro
GROUP BY livro.status
HAVING COUNT(1) < 3;

--Exercício 18: Endereços com Muitos Clientes: Liste os endereços que possuem mais de 5 clientes morando.
SELECT cliente.endereco, COUNT(1) AS clientes_morando FROM cliente
GROUP BY cliente.endereco
HAVING COUNT(1) > 5;

--Exercício 19: Empréstimos de livros específicos: Liste IDs de livros que foram emprestados mais de 15 vezes.
SELECT livro.id_livro, livro.nome_livro, COUNT(1) AS total_emprestimos FROM livro
JOIN emprestimo ON livro.id_livro = emprestimo.id_livro
GROUP BY livro.id_livro, livro.nome_livro
HAVING COUNT(1) > 15;

--Exercício 20: Autores e Editoras: Liste autores que trabalham com mais de uma editora diferente.
SELECT livro.autor, COUNT(DISTINCT livro.id_editora) AS total_editoras FROM livro
GROUP BY livro.autor
HAVING COUNT(DISTINCT livro.id_editora) > 1;

--Nível 3:
--Exercício 21: Relatório de Categoria: Mostre o nome da categoria e o total de livros, ordenado do maior para o menor.
SELECT categoria.nome_categoria, COUNT(1) AS total_livros FROM categoria
JOIN livro ON livro.id_categoria = categoria.id_categoria
GROUP BY categoria.id_categoria
ORDER BY total_livros DESC;

--Exercício 22: Desempenho de Editora: Nome da editora e quantidade de livros disponíveis (onde status = 'Disponível').
SELECT editora.nome_editora, COUNT(1) AS quantidade_livros FROM editora
JOIN livro ON livro.id_editora = editora.id_editora
WHERE livro.status = 'Disponível'
GROUP BY editora.id_editora, editora.nome_editora;

--Exercício 23: Ranking de Leitura: Nome do cliente e total de livros já pegos (JOIN cliente + emprestimo).
SELECT cliente.nome_cliente, COUNT(1) AS total_livros_pegos FROM cliente
JOIN emprestimo ON emprestimo.id_cliente = cliente.id_cliente
GROUP BY cliente.id_cliente
ORDER BY total_livros_pegos DESC;

--Exercício 24: Multas por Cliente: Nome do cliente e total de multas acumuladas.
SELECT cliente.nome_cliente, COUNT(1) AS total_multas FROM cliente
JOIN emprestimo ON cliente.id_cliente = emprestimo.id_cliente
JOIN multas ON multas.id_emprestimo = emprestimo.id_emprestimo
GROUP BY cliente.id_cliente
ORDER BY total_multas DESC;

--Exercício 25: Livros por Categoria e Status: Agrupe por nome_categoria E status para ver o saldo de cada seção.
SELECT categoria.nome_categoria, livro.status, COUNT(1) AS total_livros FROM categoria
JOIN livro ON categoria.id_categoria = livro.id_categoria
GROUP BY categoria.nome_categoria, livro.status;

--Exercício 26: Mês de Empréstimo: Extraia o mês da data_emprestimo e conte quantos empréstimos ocorreram em cada mês.
SELECT strftime('%m', data_emprestimo) AS mes, COUNT(1) AS total_emprestimos FROM emprestimo
GROUP BY strftime('%m', data_emprestimo)
ORDER BY mes;

--Exercício 27: Fidelidade de Autores: Nome da editora e quantos autores diferentes ela publica.
SELECT editora.nome_editora, COUNT(DISTINCT livro.autor) AS total_autores FROM editora
JOIN livro ON livro.id_editora = editora.id_editora
GROUP BY editora.id_editora, editora.nome_editora;

--Exercício 28: Editoras e Categorias: Para cada editora, mostre quantas categorias diferentes de livros ela possui.
SELECT editora.nome_editora, COUNT(DISTINCT categoria.id_categoria) AS total_categorias FROM livro
JOIN editora ON editora.id_editora = livro.id_editora
JOIN categoria ON categoria.id_categoria = livro.id_categoria
GROUP BY editora.id_editora, editora.nome_editora;

--Exercício 29: Média de Multas: Mostre a média de multas por cliente (requer COUNT e subquery ou join complexo).
SELECT cliente.nome_cliente, 
	   COUNT(multas.id_multa) * 1.0 / COUNT(DISTINCT emprestimo.id_emprestimo) AS media_multas 
FROM cliente
JOIN emprestimo ON cliente.id_cliente = emprestimo.id_cliente
LEFT JOIN multas ON multas.id_emprestimo = emprestimo.id_emprestimo
GROUP BY cliente.id_cliente, cliente.nome_cliente;

--Extra: Relatório Final: Nome da categoria, nome da editora e o total de livros que cruzam essas duas informações.
SELECT categoria.nome_categoria, editora.nome_editora, COUNT(livro.id_livro) AS total_livros FROM livro
JOIN categoria ON categoria.id_categoria = livro.id_categoria
JOIN editora ON editora.id_editora = livro.id_editora
GROUP BY categoria.nome_categoria, editora.nome_editora;

 
INSERT INTO multas (nome_multa, id_emprestimo) VALUES 
('Multa por Atraso Leve - 1 dia', 1),
('Multa por Atraso Moderado - 5 dias', 2),
('Multa por Atraso Grave - 15 dias', 3),
('Multa por Atraso Leve - 2 dias', 4),
('Multa por Atraso Moderado - 7 dias', 5),
('Multa por Atraso Leve - 1 dia', 6),
('Multa por Atraso Gravíssimo - 30 dias', 7),
('Multa por Atraso Moderado - 4 dias', 8),
('Multa por Atraso Moderado - 6 dias', 9),
('Multa por Atraso Moderado - 8 dias', 10),
('Multa por Atraso Grave - 12 dias', 11),
('Multa por Atraso Gravíssimo - 20 dias', 12),
('Multa por Atraso Leve - 3 dias', 13),
('Multa por Atraso Moderado - 5 dias', 14),
('Multa por Atraso Moderado - 9 dias', 15),
('Multa por Atraso Grave - 11 dias', 16),
('Multa por Atraso Leve - 2 dias', 17),
('Multa por Atraso Moderado - 4 dias', 18),
('Multa por Atraso Gravíssimo - 30 dias', 19),
('Multa por Atraso Grave - 14 dias', 20),
('Multa por Atraso Moderado - 5 dias', 21),
('Multa por Atraso Moderado - 6 dias', 22),
('Multa por Atraso Leve - 1 dia', 23),
('Multa por Atraso Grave - 10 dias', 24),
('Multa por Atraso Leve - 2 dias', 25),
('Multa por Atraso Moderado - 7 dias', 26),
('Multa por Atraso Moderado - 8 dias', 27),
('Multa por Atraso Leve - 3 dias', 28),
('Multa por Atraso Moderado - 4 dias', 29),
('Multa por Atraso Grave - 12 dias', 30),
('Multa por Atraso Moderado - 5 dias', 31),
('Multa por Atraso Moderado - 9 dias', 32),
('Multa por Atraso Leve - 2 dias', 33),
('Multa por Atraso Leve - 1 dia', 34),
('Multa por Atraso Moderado - 6 dias', 35),
('Multa por Atraso Gravíssimo - 25 dias', 36),
('Multa por Atraso Leve - 3 dias', 37),
('Multa por Atraso Grave - 10 dias', 38),
('Multa por Atraso Moderado - 4 dias', 39),
('Multa por Atraso Moderado - 7 dias', 40),
('Multa por Atraso Moderado - 8 dias', 41),
('Multa por Atraso Leve - 2 dias', 42),
('Multa por Atraso Moderado - 5 dias', 43),
('Multa por Atraso Grave - 11 dias', 44),
('Multa por Atraso Grave - 13 dias', 45),
('Multa por Atraso Moderado - 6 dias', 46),
('Multa por Atraso Leve - 1 dia', 47),
('Multa por Atraso Moderado - 9 dias', 48),
('Multa por Atraso Leve - 3 dias', 49),
('Multa por Atraso Moderado - 4 dias', 50);

INSERT INTO livro (nome_livro, status, id_editora, id_categoria, autor) VALUES 
('Dom Casmurro', 'Disponível', 1, 1, 'Machado de Assis'),
('Memórias Póstumas de Brás Cubas', 'Disponível', 1, 1, 'Machado de Assis'),
('O Alquimista', 'Emprestado', 2, 2, 'Paulo Coelho'),
('1984', 'Disponível', 3, 3, 'George Orwell'),
('A Revolução dos Bichos', 'Disponível', 3, 3, 'George Orwell'),
('O Pequeno Príncipe', 'Disponível', 4, 4, 'Antoine de Saint-Exupéry'),
('O Hobbit', 'Disponível', 5, 2, 'J.R.R. Tolkien'),
('A Sociedade do Anel', 'Emprestado', 5, 2, 'J.R.R. Tolkien'),
('Harry Potter e a Pedra Filosofal', 'Disponível', 6, 2, 'J.K. Rowling'),
('Harry Potter e a Câmara Secreta', 'Disponível', 6, 2, 'J.K. Rowling'),
('O Código Da Vinci', 'Disponível', 2, 8, 'Dan Brown'),
('Anjos e Demônios', 'Disponível', 2, 8, 'Dan Brown'),
('Cem Anos de Solidão', 'Disponível', 7, 1, 'Gabriel García Márquez'),
('O Amor nos Tempos do Cólera', 'Disponível', 7, 1, 'Gabriel García Márquez'),
('Orgulho e Preconceito', 'Disponível', 8, 12, 'Jane Austen'),
('Razão e Sensibilidade', 'Disponível', 8, 12, 'Jane Austen'),
('O Grande Gatsby', 'Disponível', 9, 1, 'F. Scott Fitzgerald'),
('Crime e Castigo', 'Emprestado', 10, 1, 'Fiódor Dostoiévski'),
('Os Irmãos Karamazov', 'Disponível', 10, 1, 'Fiódor Dostoiévski'),
('O Retrato de Dorian Gray', 'Disponível', 8, 1, 'Oscar Wilde'),
('A Metamorfose', 'Disponível', 11, 1, 'Franz Kafka'),
('Ensaio Sobre a Cegueira', 'Disponível', 1, 1, 'José Saramago'),
('O Evangelho Segundo Jesus Cristo', 'Disponível', 1, 1, 'José Saramago'),
('A Menina que Roubava Livros', 'Disponível', 2, 13, 'Markus Zusak'),
('O Diário de Anne Frank', 'Disponível', 7, 20, 'Anne Frank'),
('Sapiens', 'Disponível', 8, 25, 'Yuval Noah Harari'),
('Homo Deus', 'Disponível', 1, 25, 'Yuval Noah Harari'),
('A Guerra dos Tronos', 'Emprestado', 12, 2, 'George R.R. Martin'),
('A Fúria dos Reis', 'Disponível', 12, 2, 'George R.R. Martin'),
('Drácula', 'Disponível', 13, 6, 'Bram Stoker'),
('Frankenstein', 'Disponível', 13, 6, 'Mary Shelley'),
('Um Estudo em Vermelho', 'Disponível', 14, 10, 'Arthur Conan Doyle'),
('O Cão dos Baskerville', 'Disponível', 14, 10, 'Arthur Conan Doyle'),
('O Sol é Para Todos', 'Disponível', 7, 1, 'Harper Lee'),
('O Iluminado', 'Disponível', 15, 6, 'Stephen King'),
('It: A Coisa', 'Emprestado', 15, 6, 'Stephen King'),
('Moby Dick', 'Disponível', 13, 1, 'Herman Melville'),
('O Velho e o Mar', 'Disponível', 16, 1, 'Ernest Hemingway'),
('Grande Sertão: Veredas', 'Disponível', 1, 1, 'Guimarães Rosa'),
('Capitães da Areia', 'Disponível', 1, 1, 'Jorge Amado'),
('Fahrenheit 451', 'Disponível', 17, 3, 'Ray Bradbury'),
('Admirável Mundo Novo', 'Disponível', 17, 3, 'Aldous Huxley'),
('A Culpa é das Estrelas', 'Disponível', 18, 12, 'John Green'),
('Cidades de Papel', 'Disponível', 18, 12, 'John Green'),
('O Caçador de Pipas', 'Disponível', 2, 1, 'Khaled Hosseini'),
('A Cidade do Sol', 'Disponível', 2, 1, 'Khaled Hosseini'),
('O Leão, a Feiticeira e o Guarda-Roupa', 'Disponível', 19, 2, 'C.S. Lewis'),
('Persépolis', 'Disponível', 1, 39, 'Marjane Satrapi'),
('V de Vingança', 'Disponível', 20, 39, 'Alan Moore'),
('Watchmen', 'Disponível', 20, 39, 'Alan Moore');

INSERT INTO emprestimo (nome_emprestimo, id_cliente, id_livro, data_emprestimo, data_devolucao) VALUES 
('Leitura de Férias', 1, 1, '2024-01-02', '2024-01-17'),
('Pesquisa Acadêmica - História', 2, 2, '2024-01-03', '2024-01-18'),
('Projeto de Literatura Brasileira', 3, 3, '2024-01-05', '2024-01-20'),
('Leitura Semanal - Ficção', 4, 4, '2024-01-07', '2024-01-22'),
('Empréstimo Prioritário', 5, 5, '2024-01-10', '2024-01-25'),
('Consulta Rápida - Referência', 6, 6, '2024-01-12', '2024-01-27'),
('Leitura de Lazer - Final de Semana', 7, 7, '2024-01-15', '2024-01-30'),
('Estudo de Idiomas', 8, 8, '2024-01-18', '2024-02-02'),
('Reserva da Comunidade', 9, 9, '2024-01-20', '2024-02-04'),
('Material de Apoio TCC', 10, 10, '2024-01-22', '2024-02-06'),
('Leitura Coletiva - Clube do Livro', 11, 11, '2024-01-25', '2024-02-09'),
('Pesquisa Científica', 12, 12, '2024-01-28', '2024-02-12'),
('Empréstimo Especial Verão', 13, 13, '2024-02-01', '2024-02-16'),
('Renovação Semestral', 14, 14, '2024-02-03', '2024-02-18'),
('Acervo Clássico', 15, 15, '2024-02-05', '2024-02-20'),
('Leitura Infantil Sugerida', 16, 16, '2024-02-07', '2024-02-22'),
('Manual Técnico de TI', 17, 17, '2024-02-10', '2024-02-25'),
('Guia de Viagem Experimental', 18, 18, '2024-02-12', '2024-02-27'),
('Poesia e Filosofia', 19, 19, '2024-02-15', '2024-03-01'),
('Empréstimo Interbibliotecas', 20, 20, '2024-02-18', '2024-03-04'),
('Romance Contemporâneo', 21, 21, '2024-02-20', '2024-03-06'),
('Biografia e Memórias', 22, 22, '2024-02-22', '2024-03-08'),
('Quadrinhos e HQs', 23, 23, '2024-02-25', '2024-03-11'),
('Terror e Mistério', 24, 24, '2024-02-28', '2024-03-14'),
('Autoajuda e Desenvolvimento', 25, 25, '2024-03-01', '2024-03-16'),
('Empréstimo Curto Prazo', 26, 26, '2024-03-03', '2024-03-18'),
('Pesquisa Sociológica', 27, 27, '2024-03-05', '2024-03-20'),
('Material Didático - Matemática', 28, 28, '2024-03-07', '2024-03-22'),
('Leitura Noturna', 29, 29, '2024-03-10', '2024-03-25'),
('Projeto Literatura Inglesa', 30, 30, '2024-03-12', '2024-03-27'),
('Ensaios Críticos', 31, 31, '2024-03-15', '2024-03-30'),
('Obra de Arte e Design', 32, 32, '2024-03-18', '2024-04-02'),
('Coleção Digital (Apoio)', 33, 33, '2024-03-20', '2024-04-04'),
('Culinária e Gastronomia', 34, 34, '2024-03-22', '2024-04-06'),
('Religião e Espiritualidade', 35, 35, '2024-03-25', '2024-04-09'),
('Clássicos do Cinema', 36, 36, '2024-03-28', '2024-04-12'),
('Empréstimo VIP', 37, 37, '2024-04-01', '2024-04-16'),
('Leitura de Viagem de Negócios', 38, 38, '2024-04-03', '2024-04-18'),
('Estudo de Geopolítica', 39, 39, '2024-04-05', '2024-04-20'),
('Série de Suspense Policial', 40, 40, '2024-04-07', '2024-04-22'),
('Análise Literária Pós-Graduação', 41, 41, '2024-04-10', '2024-04-25'),
('Empréstimo Extraordinário', 42, 42, '2024-04-12', '2024-04-27'),
('Ficção Especulativa', 43, 43, '2024-04-15', '2024-04-30'),
('Drama e Tragédia Grega', 44, 44, '2024-04-18', '2024-05-03'),
('Ciência e Meio Ambiente', 45, 45, '2024-04-20', '2024-05-05'),
('Leitura de Autoconhecimento', 46, 46, '2024-04-22', '2024-05-07'),
('Empréstimo Administrativo', 47, 47, '2024-04-25', '2024-05-10'),
('Cultura Pop e Mídia', 48, 48, '2024-04-28', '2024-05-13'),
('Literatura Infanto-Juvenil', 49, 49, '2024-05-01', '2024-05-16'),
('Leitura de Fim de Tarde', 50, 50, '2024-05-03', '2024-05-18');

INSERT INTO editora (nome_editora) VALUES 
('Companhia das Letras'), ('Editora Arqueiro'), ('Penguin Books'), ('Editora Salamandra'), ('HarperCollins'),
('Rocco'), ('Editora Record'), ('L&PM Editores'), ('Cosac Naify'), ('Editora 34'),
('Zahar'), ('Editora Leya'), ('Martin Claret'), ('Editora Atlas'), ('Editora Bertrand Brasil'),
('Editora Objetiva'), ('Editora Intrínseca'), ('Editora Sextante'), ('Editora Thomas Nelson'), ('DC Comics'),
('Marvel Comics'), ('Editora Globo'), ('Editora Abril'), ('Editora Planeta'), ('Editora Suma'),
('Editora DarkSide'), ('Editora Aleph'), ('Editora Geração'), ('Editora Nova Fronteira'), ('Editora Autêntica'),
('Editora Vozes'), ('Editora Cortez'), ('Editora Malasartes'), ('Editora Todavia'), ('Editora Antofágica'),
('Editora Wish'), ('Editora Pipoca & Nanquim'), ('Editora Veneta'), ('Editora Devir'), ('Editora Conrad'),
('Editora Panini'), ('Editora JBC'), ('Editora NewPOP'), ('Editora Gutenberg'), ('Editora Nemo'),
('Editora Contexto'), ('Editora Senac'), ('Editora Blucher'), ('Editora Pearson'), ('Editora Saraiva'), ('Editora Senac');

INSERT INTO cliente (nome_cliente, telefone, endereco, cpf) VALUES 
('Ana Silva', '(11) 98765-4321', 'Rua das Flores, 123', '123.456.789-01'),
('Bruno Oliveira', '(21) 99888-7766', 'Av. Brasil, 500', '234.567.890-12'),
('Carla Souza', '(31) 98877-6655', 'Rua Bahia, 45', '345.678.901-23'),
('Diego Santos', '(41) 97766-5544', 'Rua das Palmeiras, 89', '456.789.012-34'),
('Elena Pereira', '(51) 96655-4433', 'Av. Ipiranga, 1010', '567.890.123-45'),
('Fernando Costa', '(61) 95544-3322', 'Setor Comercial Sul, s/n', '678.901.234-56'),
('Gabriela Lima', '(71) 94433-2211', 'Ladeira da Barra, 22', '789.012.345-67'),
('Hugo Ferreira', '(81) 93322-1100', 'Rua do Sol, 300', '890.123.456-78'),
('Isabela Rocha', '(91) 92211-0099', 'Av. Nazaré, 456', '901.234.567-89'),
('João Mendes', '(11) 91100-9988', 'Rua Augusta, 1500', '012.345.678-90'),
('Karen Alves', '(21) 90099-8877', 'Rua Voluntários da Pátria, 12', '112.223.334-45'),
('Lucas Barbosa', '(31) 3222-4455', 'Rua Curitiba, 78', '223.334.445-56'),
('Mariana Castro', '(41) 3333-5566', 'Rua XV de Novembro, 200', '334.445.556-67'),
('Nicolas Dias', '(51) 3444-6677', 'Rua dos Andradas, 55', '445.556.667-78'),
('Olivia Esteves', '(61) 3555-7788', 'Asa Norte, Bloco C', '556.667.778-89'),
('Pedro Farias', '(71) 3666-8899', 'Av. Sete de Setembro, 88', '667.778.889-90'),
('Queila Garcia', '(81) 3777-9900', 'Rua da Aurora, 101', '778.889.990-01'),
('Rafael Henrique', '(91) 3888-0011', 'Travessa Rui Barbosa, 9', '889.990.001-12'),
('Sofia Inácio', '(11) 5555-1234', 'Alameda Santos, 400', '990.001.112-23'),
('Tiago Jorge', '(21) 4444-5678', 'Av. Rio Branco, 100', '001.112.223-34'),
('Ursula Klein', '(31) 2222-9876', 'Rua do Amendoim, 15', '121.232.343-54'),
('Vitor Lopes', '(41) 1111-2222', 'Rua Itupava, 670', '232.343.454-65'),
('Beatriz Reis', '(51) 8888-9999', 'Av. Protásio Alves, 33', '343.454.565-76'),
('Yara Oliveira', '(61) 7777-8888', 'Taguatinga Sul, QS 5', '454.565.676-87'),
('Caio Oliveira', '(71) 6666-7777', 'Rio Vermelho, 44', '565.676.787-98'),
('Igor Zanetti', '(81) 5555-6666', 'Rua da Guia, 77', '676.787.898-09'),
('Larissa Cordeiro', '(91) 4444-5555', 'Rua das Maravilhas, 1', '787.898.909-10'),
('Murilo Duarte', '(11) 3333-4444', 'Estrada do Parque, 500', '898.909.010-21'),
('Sabrina Justo', '(21) 2222-3333', 'Sobral, Centro', '909.010.121-32'),
('Túlio Lemos', '(31) 1111-0000', 'Bairro de Lourdes, 99', '010.121.232-43'),
('Eliana Xavier', '(41) 9999-1111', 'Rua do SBT, 4', '111.000.111-00'),
('Fernando Oliveira', '(51) 8888-2222', 'Rua da Política, 13', '222.111.222-11'),
('Gisele Bündchen', '(61) 7777-3333', 'Passarela da Moda, 10', '333.222.333-22'),
('Heloísa Pinheiro', '(71) 6666-4444', 'Rua de Ipanema, 15', '444.333.444-33'),
('Igor Cavalera', '(81) 5555-5555', 'Rua do Rock, 666', '555.444.555-44'),
('Jair Rodrigues', '(91) 4444-6666', 'Av. Majestade, 77', '666.555.666-55'),
('Kelly Medeiros', '(11) 3333-7777', 'Rua do Pop, 2000', '777.666.777-66'),
('Luan Vieira', '(21) 2222-8888', 'Meteoro da Paixão, 8', '888.777.888-77'),
('Marta Gomes', '(31) 1111-9999', 'Estádio Independência', '999.888.999-88'),
('Zuleica Queiroz', '(41) 9090-8080', 'Vila Belmiro, 10', '000.999.000-99'),
('Otávio Mesquita', '(51) 8080-7070', 'Noite Adentro, 50', '123.123.123-12'),
('Patrícia Cordeiro', '(61) 7070-6060', 'Cidade do México, 1', '234.234.234-23'),
('Eduardo Carvalho', '(71) 6060-5050', 'Vila do Chaves, 14', '345.345.345-34'),
('Felipe Massa', '(81) 5050-4040', 'SBT Interior, 100', '456.456.456-45'),
('Silvio Amaral', '(91) 4040-3030', 'Rua do Baú, 1000', '567.567.567-56'),
('Júlio Gesser', '(11) 3030-2020', 'Rua do Humor, 22', '678.678.678-67'),
('Ulysses Guimarães', '(21) 2020-1010', 'Esplanada, Bloco H', '789.789.789-78'),
('Vera Cordeiro', '(31) 1010-0000', 'Leblon, 45', '890.890.890-89'),
('Wagner Klettenberg', '(41) 9900-1100', 'Capitão Nascimento, 01', '901.901.901-90'),
('Yasmin Paiva', '(51) 8800-2200', 'Maracanã, Portão 18', '012.012.012-01');

INSERT INTO categoria (nome_categoria) VALUES 
('Ficção Científica'), ('Fantasia'), ('Distopia'), ('Cyberpunk'), ('Steampunk'),
('Terror'), ('Horror Cósmico'), ('Suspense'), ('Thriller'), ('Policial'),
('Mistério'), ('Romance'), ('Romance Histórico'), ('Romance de Época'), ('Drama'),
('Tragédia'), ('Comédia'), ('Sátira'), ('Autoajuda'), ('Biografia'),
('Autobiografia'), ('Memórias'), ('História'), ('Geografia'), ('Filosofia'),
('Psicologia'), ('Sociologia'), ('Antropologia'), ('Religião'), ('Espiritualidade'),
('Esoterismo'), ('Poesia'), ('Antologia'), ('Contos'), ('Crônica'),
('Ensaios'), ('Literatura Infantil'), ('Literatura Juvenil (YA)'), ('Graphic Novel'), ('Mangá'),
('História em Quadrinhos'), ('Aventura'), ('Faroeste (Western)'), ('Guerra'), ('Espionagem'),
('Culinária'), ('Saúde e Bem-estar'), ('Negócios'), ('Finanças'), ('Tecnologia');