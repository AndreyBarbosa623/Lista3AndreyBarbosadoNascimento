# Lista3AndreyBarbosadoNascimento
Passo a Passo — Colocando test_hero_unit.py e Rodando com a Aplicação
Projeto: Jornada — D&D: Debugs and Developers

Módulo avaliado: heroes (HeroModelUnitTests)

Pré-requisitos
Python (com venv e Django configurados no projeto)

Node.js e npm (para o front-end Next.js)

Git Bash (no Windows, recomendado para rodar os comandos do projeto)

1. Posicionar o arquivo test_hero_unit.py no projeto
Obtenha o repositório da aplicação (jornada) e acesse a raiz do projeto.

Copie o arquivo test_hero_unit.py para dentro da pasta do módulo heroes do back-end

2. Preparar o ambiente do Back-end e aplicar as migrations
Na raiz do repositório (jornada), certifique-se que o ambiente virtual esteja pronto e o banco atualizado:

Bash
python -m venv back-end/.venv
ln -s Scripts back-end/.venv/bin
back-end/.venv/bin/pip install -r back-end/requirements.txt
back-end/.venv/bin/python back-end/manage.py migrate

3. Executar os 10 testes unitários de test_hero_unit.py
Com o arquivo salvo em back-end/apps/heroes/test_hero_unit.py, rode na raiz do repositório:

Bash
back-end/.venv/bin/python back-end/manage.py test apps.heroes.test_hero_unit
Se quiser rodar todos os testes do app heroes em conjunto:

Bash
back-end/.venv/bin/python back-end/manage.py test apps.heroes
