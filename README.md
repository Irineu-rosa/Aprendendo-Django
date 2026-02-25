Projeto Django - exdjango

Este projeto é um sistema web desenvolvido com Django, contendo funcionalidades de cadastro e listagem de usuários e carros apenas para fim de entendimento da ferramenta django.

Requisitos

- Python 3.8 ou superior
- Django 4.x ou superior
- Pip (gerenciador de pacotes Python)

Instalação

Clone o repositório:
   git clone <url-do-repositorio>

Acesse a pasta do projeto:
   cd exdjango

Crie um ambiente virtual (recomendado):
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac

Instale as dependências:
   pip install django

Configuração
- O banco de dados padrão é SQLite, já configurado em `settings.py`.
- Os arquivos estáticos e templates estão organizados em `core/static/core` e `core/templates/core`.

Como rodar o projeto

Aplique as migrações:   
   python manage.py migrate   

Crie um superusuário (opcional):
   python manage.py createsuperuser

Inicie o servidor:   
   python manage.py runserver

Acesse no navegador:
   - http://127.0.0.1:8000/

Dicas:

- Para adicionar novos usuários ou carros, utilize os menus do sistema.
- Caso altere arquivos estáticos (CSS/JS), use:

  python manage.py collectstatic

- Se encontrar erros de permissão, execute o terminal como administrador.

Estrutura principal:

- `core/` - App principal
- `core/static/core/` - Arquivos CSS e JS
- `core/templates/core/` - Templates HTML
- `db.sqlite3` - Banco de dados
- `manage.py` - Gerenciador Django
