# Especialização do `dio-agent` em Cibersegurança

Projeto desenvolvido para o desafio da DIO com o objetivo de especializar um agente de IA como mentor em análise de vulnerabilidades e boas práticas defensivas (AppSec), utilizando configuração baseada em arquivos Markdown.

## Estrutura do Projeto

```text
Dio_agent/
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md   # Fundamentos, tríade CIA e boas práticas
│   └── persona.md               # Postura de mentor em cibersegurança
├── skills/
│   └── vulnerability-analysis/
│       ├── README.md            # Documentação da skill
│       └── SKILL.md             # Regras obrigatórias e formato de saída
├── AGENTS.md                    # Registro da skill criada
└── app.py                       # Código de exemplo para análise
