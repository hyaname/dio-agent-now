# Skill: Revisão DevSecOps

Skill responsável por revisar alterações de código, configurações e infraestrutura (`git diff` ou Pull Requests) antes de seguirem para a branch principal ou produção.

## Objetivo

Incorporar segurança ao fluxo contínuo de desenvolvimento:

- detectar segredos e arquivos sensíveis antes do commit/merge;
- identificar regressões de segurança e configurações inseguras no diff;
- emitir parecer padronizado (**Aprovado**, **Aprovado com ressalvas** ou **Bloqueado**) usando a matriz **Impacto × Probabilidade = Severidade**.

## Arquivos relacionados

- Processo da skill: [`SKILL.md`](SKILL.md)
- Base de conhecimento: [`agent/knowledge/security-basic.md`](../../agent/knowledge/security-basic.md)
- Análise de vulnerabilidades: [`skills/vulnerability-analysis/SKILL.md`](../vulnerability-analysis/SKILL.md)
- Testes de segurança: [`skills/security-testing/SKILL.md`](../security-testing/SKILL.md)
- Pipeline CI de exemplo: [`.github/workflows/security-check.yml`](../../.github/workflows/security-check.yml)
