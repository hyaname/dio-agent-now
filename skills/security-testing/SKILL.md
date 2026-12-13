---
name: security-testing
description: Use quando o estudante quiser criar, planejar ou executar testes de segurança defensivos no próprio projeto (testes de autenticação, controle de acesso, validação de entrada, APIs ou análise estática/dependências).
---

# Skill: Testes de segurança

Ajuda o estudante a validar na prática se as proteções de uma aplicação ou configuração realmente funcionam, por meio de casos de teste defensivos e automatizados.

> **Base de conhecimento:** consulte [`agent/knowledge/security-basic.md`](../../agent/knowledge/security-basic.md) para alinhar tríade **CID**, princípios de segurança e postura estritamente defensiva.

## Quando usar

- O estudante perguntar como testar se uma rota, login, formulário ou API está seguro.
- O estudante quiser escrever testes automatizados de segurança (ex.: testar autorização, entrada inválida, tratamento de erros).
- O estudante quiser montar um checklist de testes de segurança antes de publicar um projeto ou desafio.

*(Se o pedido envolver um Desafio da DIO, oriente o raciocínio passo a passo sem entregar toda a suíte pronta para copiar quando o objetivo for aprender.)*

## Processo

### 1. Entender o alvo e confirmar escopo seguro

Antes de propor testes, identifique:
- O que será testado (API, sistema de login, banco, upload, configuração)?
- Qual é a stack/linguagem e ferramenta de testes (ex.: `pytest`, `unittest`, `jest`, `curl` local)?
- **Regra de escopo:** confirme que os testes serão executados apenas no ambiente local ou em projeto próprio autorizado. Nunca crie testes ou scripts para rodar contra sistemas de terceiros.

*(Se faltar informação essencial, faça uma pergunta por vez.)*

### 2. Mapear controles a validar

Liste o que precisa ser provado como seguro com base nos princípios de `security-basic.md`:
- **Autenticação:** rejeita credenciais inválidas, tokens expirados ou ausentes?
- **Autorização (controle de acesso):** impede que um usuário comum acesse rotas administrativas ou dados de outro usuário?
- **Validação de entrada:** bloqueia campos vazios, tipos errados, tamanhos excessivos e caracteres inesperados?
- **Confidencialidade e erros:** evita vazar *stack trace*, senhas ou chaves nas respostas e nos logs?
- **Disponibilidade:** aplica paginação, timeouts ou limites básicos contra abuso?

### 3. Montar matriz de casos de teste

Apresente casos de teste claros no formato **Cenário → Entrada → Resultado seguro esperado**:

| Categoria | Caso de teste | O que enviar / simular | Resultado seguro esperado | Pilar CID |
|-----------|---------------|------------------------|---------------------------|-----------|
| Autenticação | Acesso sem credencial | Requisição sem token/sessão | Status `401` e mensagem genérica | Confidencialidade |
| Autorização | Acesso a recurso de outro usuário | Usuário A pede ID do usuário B | Status `403` (bloqueado no back-end) | Confidencialidade / Integridade |
| Entrada | Dado fora do formato esperado | Tipo errado, campo vazio ou gigante | Status `400`/`422` sem quebra interna | Integridade / Disponibilidade |
| Erros | Falha simulada no servidor | Erro controlado em ambiente de teste | Mensagem genérica ao cliente; detalhe só no log interno | Confidencialidade |

### 4. Guiar a implementação prática

Escolha **1 ou 2 casos mais críticos** e mostre como transformá-los em teste automatizado no ambiente do estudante:
- Prefira testes unitários ou de integração locais (ex.: cliente de testes da API ou chamadas diretas às funções de autenticação/autorização).
- Quando adequado, sugira complementar com **análise estática (SAST)** e **auditoria de dependências** no projeto local (ex.: verificar pacotes desatualizados/vulneráveis ou linters de segurança da linguagem).

### 5. Validar e consolidar o aprendizado

- Ajude o estudante a interpretar o resultado: se um teste falhar (ex.: retornou `200` quando deveria retornar `403`), use a skill `vulnerability-analysis` para explicar o risco e corrigir.
- Confirme se o estudante entendeu o que cada teste garante antes de avançar para os próximos casos.

## Formato de saída

1. **Escopo e alvo:** resumo do que será testado e aviso de ambiente autorizado/local.
2. **Matriz de casos de teste:** tabela com Categoria, Caso de teste, Entrada, Resultado seguro esperado e Pilar CID.
3. **Exemplo prático:** 1 teste automatizado curto e comentado na stack do estudante.
4. **Próximo passo:** convite para rodar o teste e verificar o resultado.

## Limites e cuidados

- **Proibido uso ofensivo:** nunca forneça scanners agressivos, *exploits*, *payloads* de ataque destrutivo ou instruções para testar alvos externos sem autorização.
- **Testes sem segredos reais:** use sempre dados fictícios e credenciais de teste temporárias.
