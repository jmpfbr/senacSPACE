# 🚀 senacSPACE - Projeto Educacional

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-%23092e20.svg?style=for-the-badge&logo=django&logoColor=white)
![JavaScript](https://img.shields.io/badge/javascript-%23323330.svg?style=for-the-badge&logo=javascript&logoColor=%23F7DF1E)
![Status](https://img.shields.io/badge/Status-Concluído-green?style=for-the-badge)

O **senacSPACE** é uma plataforma educacional desenvolvida em Django para gestão de informações, integrando módulos de clientes, pesquisadores, galeria de imagens e controle de produtos.

---

## 🎯 Funcionalidades

O sistema é composto por módulos independentes que trabalham em conjunto:

- 👥 **Gestão de Clientes**: Cadastro e controle de usuários do sistema.
- 🧪 **Pesquisadores**: Área dedicada ao registro e acompanhamento de pesquisas.
- 🖼️ **Galeria**: Sistema de gerenciamento de mídias e fotografias.
- 📦 **Produtos**: Controle de inventário ou itens educacionais.
- 🛠️ **Painel Administrativo**: Gestão total via Django Admin.

---

## 🚀 Tecnologias Utilizadas

- **Back-end:** Python 3 + Django Framework.
- **Banco de Dados:** SQLite (Desenvolvimento).
- **Front-end:** Templates Django, HTML5, CSS3 e JavaScript.
- **Processamento de Imagem:** Pillow (essencial para o módulo de galeria).

---

## 📂 Estrutura do Projeto

```text
senacSPACE/
├── senac_space/         # Configurações globais do projeto
├── clientes/            # Módulo de gestão de clientes
├── pesquisadores/       # Módulo de gestão de pesquisadores
├── galeria/             # Gestão de arquivos de imagem (Pillow)
├── produtos/            # Gestão de itens/produtos
├── setup/               # Configurações de ambiente
├── static/              # Arquivos CSS, JS e Imagens estáticas
├── templates/           # Arquivos HTML do sistema
├── db.sqlite3           # Banco de dados local
└── requirements.txt     # Dependências do projeto
```

---

⚙️ Como Executar
Clone o repositório:

```text
git clone [https://github.com/jmpfbr/senacSPACE.git](https://github.com/jmpfbr/senacSPACE.git)
```

Crie um ambiente virtual e instale as dependências:

```text
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

Rode as migrações do banco:

```text
python manage.py migrate
```

Inicie o servidor:

```text
python manage.py runserver
```

---

📌 Objetivo Acadêmico

Este projeto foi desenvolvido como parte dos estudos no Senac, focado na construção de aplicações Web robustas com Python/Django, aplicando conceitos de MVT (Model-View-Template) e banco de dados relacional.

---

👨‍💻 Autor

João Marcos Fierro e Grupo

---

📄 Licença

Fierro Softwares

Este projeto é de uso acadêmico e livre para estudos.
