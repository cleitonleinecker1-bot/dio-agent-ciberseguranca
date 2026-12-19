# Fundamentos de Segurança da Informação

## Conceitos Essenciais
- **Vulnerabilidade:** Fraqueza em um sistema, código ou processo que pode ser explorada (ex.: SQL Injection por concatenação de string).
- **Ameaça:** Agente ou evento com potencial de causar dano explorando uma vulnerabilidade (ex.: atacante externo ou falha humana).
- **Risco:** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto ao negócio ou ao sistema.

## Tríade CIA (CID)
- **Confidencialidade:** Garantir que a informação seja acessada apenas por pessoas autorizadas (ex.: criptografia, controle de acesso).
- **Integridade:** Garantir que os dados não sejam alterados de forma indevida ou sem autorização (ex.: consultas parametrizadas, hashes).
- **Disponibilidade:** Garantir que o sistema e os dados estejam acessíveis quando necessário (ex.: backups, redundância, proteção contra DoS).

## Boas Práticas Defensivas
- Validar e sanitizar todas as entradas do usuário.
- Usar sempre consultas parametrizadas (Prepared Statements) em bancos de dados.
- Aplicar o princípio do menor privilégio.
- Manter apenas serviços e portas estritamente necessários expostos.
