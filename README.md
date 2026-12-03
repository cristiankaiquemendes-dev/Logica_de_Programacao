# Logica_de_Programacao
Conteúdo do curso de Lógica de programação no IJCPM- Riomar Kennedy

# COMANDOS INICIAIS DO GIT

## CLONAR
git clone
<!-- Para colar o caminho do repositório utilize [SHIFT] + [INSERT] -->


## PRIMEIRA CONEXÃO DO USUÁRIO DO REPOSITÓRIO
git config --global user.email "cristianmendess011@gmail.com"
git config --global user.name "cristiankaiquemendes-dev"


<!-- É importante estar conectado no github para o sistema permitir atualização. -->

## ROTINA PARA ATUALIZAR O REPOSITÓRIO (ENVIO)
git add .
git commit -m "aula 1"
git push

## ROTINA PARA ATUALIZAR LOCAL (DOWNLOAD)
git pull origin main

o main é a branch principal do repositório

## USO DE BRANCH
git branch
<!-- listar as branch(ramos da árvore principal) -->

git switch -c aula 3
<!-- criar uma nova branch -->

git switch aula 3
<!-- para mudar de branch>

git push -u origin aula 3
<!-- sempre na primeira vez, depois só use o git push -->

