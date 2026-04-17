🧙 Dungeon Narrator Agent

Agente de IA narrador para aventuras de RPG em dungeons, utilizando um sistema próprio e simplificado, focado em exploração, sobrevivência e decisões de alto risco.

O projeto foi desenvolvido para rodar com Google ADK, combinando prompt engineering, estado persistente de jogo e mapa lógico de dungeon, criando uma experiência de dungeon crawler narrativo onde o jogador deve mapear caminhos, lidar com perigos reais e sofrer consequências permanentes.

====================================================================================

🎯 Objetivo do Projeto

Criar um agente narrador que:

Conduza uma aventura em dungeon com começo, meio e fim

Utilize apenas três atributos centrais (Habilidade, Energia e Sorte)

Aplique regras de forma consistente durante a narração

Mantenha estado persistente da partida

Incentive o jogador a desenhar ou memorizar o mapa

Não “corrija” erros do jogador automaticamente

Trate a morte como consequência definitiva

O foco do projeto é consistência, tensão e exploração cuidadosa, não balanceamento ou fantasia heroica.

====================================================================================

🧠 Sistema de Jogo (Resumo)

O sistema utilizado pelo agente é propositalmente simples e punitivo:

Habilidade: capacidade de combate e eficiência física

Energia: pontos de vida

Sorte: recurso consumível para situações críticas

Todas as rolagens utilizam dados de seis faces (d6).
Não existem níveis, classes, perícias ou progressão tradicional.

A gestão de recursos é essencial para a sobrevivência.

====================================================================================

🗺️ Estrutura da Dungeon

A dungeon é representada de forma lógica e persistente:

Salas interligadas por corredores e bifurcações

Portas trancadas, áreas secretas e bloqueios permanentes

Salas vazias, salas com armadilhas e salas com encontros

Puzzles ambientais (alavancas, pisos falsos, pontes instáveis)

Nem todas as salas possuem recompensas.
Exploração excessiva ou descuidada pode levar à morte.

====================================================================================

📜 Prompt do Agente

O comportamento do agente é definido por um prompt versionado, armazenado em:

prompts/system_prompt.txt

Esse arquivo contém:

Regras completas do sistema

Diretrizes de narração

Estrutura da dungeon

Filosofia do jogo

Tom narrativo

O prompt é carregado dinamicamente pelo agent.py, evitando código poluído e facilitando manutenção.

====================================================================================

🧩 Estado do Jogo

O estado da partida é centralizado em um único objeto persistente, responsável por armazenar:

Sala atual e salas visitadas

Atributos do personagem (atuais e máximos)

Inventário (chaves, armas, armaduras, itens)

Armadilhas já ativadas

Puzzles resolvidos

Flags narrativas permanentes

Condição de fim de jogo

Isso garante consistência narrativa e evita contradições durante a aventura.

====================================================================================

🚀 Como Executar

Pré-requisitos:

Python 3.11+

Google ADK instalado e configurado

Execução:

adk run meu_agente

O agente será carregado automaticamente a partir da pasta meu_agente.

====================================================================================

📌 Observações Finais

Este projeto foi desenvolvido com foco em arquitetura, consistência e controle narrativo, indo além de um simples agente conversacional.

Ele serve tanto como:

Base para um dungeon crawler narrativo

Estudo de design de agentes de IA