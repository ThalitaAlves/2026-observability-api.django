1. Instalar o Django

Primeiro, é uma boa prática criar um ambiente virtual:

python3 -m venv venv
source venv/bin/activate # Linux/Mac

Depois, instale o Django: `pip install django`

2. Criar o projeto

Use o comando: `django-admin startproject config .`

3. Criar o arquivo Dockerfile com as instruções para criação da imagem.

4. Criar o arquivo docker-compose.yml para a criação de todas as imagens que é necessário para o projeto (api e banco)

5. Executar make up

## Banco de Dados da migração

Fazendo as configurações

python manage.py startapp core

Acessar o banco
docker-compose exec db psql -U admin -d api_django
