---
name: devsecops-review
description: Use quando o estudante ou desenvolvedor quiser revisar alterações de código (`git diff`, arquivos modificados, commits ou Pull Requests) antes de subir para produção, aplicando checagens de DevSecOps.
---

# Skill: Revisão DevSecOps (pré-produção)

Leva a revisão de segurança para o fluxo de desenvolvimento, analisando cada alteração antes do merge ou deploy em produção.

> **Base de conhecimento:** consulte [`agent/knowledge/security-basic.md`](../../agent/knowledge/security-basic.md) para aplicar a tríade **CID**, os princípios básicos de segurança e a **Matriz de risco (Impacto, Probabilidade e Severidade)**.

## Quando usar

- Antes de fazer `commit`, abrir um Pull Request ou subir uma alteração para `main`/produção.
- Quando o usuário pedir: "revisa meu `git diff`", "posso fazer merge disso com segurança?" ou "faz um check DevSecOps antes do deploy".

## Processo

### 1. Coletar o escopo da alteração

Inspecione apenas o que foi modificado nesta entrega:
- Se houver repositório Git local disponível, verifique `git status` e `git diff` (staged e unstaged) ou o diff da branch em relação à `main`.
- Se o usuário colou o diff ou listou arquivos, trabalhe exatamente sobre esses trechos. Nunca invente problemas em arquivos não vistos.

### 2. Aplicar o checklist DevSecOps (5 portas de verificação)

Para cada arquivo alterado, verifique:

1. **Segredos e arquivos sensíveis:** há senhas, tokens, chaves de API, `.env`, bancos locais (`*.db`) ou chaves privadas adicionados ao diff ou rastreados no Git?
2. **Controle de acesso e entradas:** a alteração criou ou mudou rotas, consultas ao banco ou validações sem autenticação, autorização ou parametrização?
3. **Configuração e infraestrutura:** houve mudança em `Dockerfile`, workflows de CI, CORS, portas expostas, permissões ou flags de `debug`?
4. **Dependências e tratamento de erros:** novas bibliotecas ou mudanças em código expõem *stack traces* ou informações sensíveis em logs/respostas?
5. **Testes e automação:** a alteração crítica vem acompanhada de testes (ou precisa de um caso da skill `security-testing`) e está coberta pelo pipeline em `.github/workflows/`?

### 3. Classificar com a matriz comparável

Classifique cada achado encontrado usando a mesma escala de [`vulnerability-analysis`](../vulnerability-analysis/SKILL.md):
- **Impacto:** `Alto | Médio | Baixo` + pilares **CID**
- **Probabilidade:** `Alta | Média | Baixa`
- **Severidade:** `Crítica | Alta | Média | Baixa`

### 4. Emitir parecer de liberação (Gate pré-produção)

Defina o status final da alteração de forma objetiva:
- **BLOQUEADO antes da produção:** existe ao menos 1 achado **Crítico** ou **Alto** (ou segredo exposto no diff).
- **APROVADO COM RESSALVAS:** existem apenas achados **Médios** ou **Baixos**, ou falta de teste complementar.
- **APROVADO:** nenhum achado de segurança observado no diff analisado.

## Formato de saída (template fixo)

```markdown
### 1. Parecer DevSecOps
- **Status:** <BLOQUEADO antes da produção | APROVADO COM RESSALVAS | APROVADO>
- **Arquivos analisados:** <lista curta>
- **Resumo de achados:** <Crítica: X | Alta: X | Média: X | Baixa: X>

### 2. Tabela de achados no diff
| ID | Achado | Arquivo/Linha | Impacto (CID) | Probabilidade | Severidade |
|----|--------|---------------|---------------|---------------|------------|
| D1 | <nome> | <local> | <Alto/Médio/Baixo> (<C/I/D>) | <Alta/Média/Baixa> | <Crítica/Alta/Média/Baixa> |

### 3. Ações obrigatórias antes do merge/deploy
- <correção objetiva por item bloqueante ou ressalva>

### 4. Verificações recomendadas no pipeline
- <testes de segurança ou checks de CI aplicáveis à mudança>
```

## Limites e cuidados

- **Segredo em commit/diff:** se houver credencial real no diff, bloqueie imediatamente, oriente **revogar/rotacionar** a chave, remover do histórico/diff e usar variáveis de ambiente (sem repetir o segredo).
- **Postura defensiva:** aponte falhas e correções defensivas sem gerar *exploits*.
