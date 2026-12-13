# 🛡️ Dio Agent Now

> Fiz esse projeto com muito carinho para o bootcamp da DIO da AWS - Cibersegurança, espero que gostem.

## Especialização dada ao agente e por quê

O agente manteve a base de mentor de tecnologia da DIO, mas foi especializado em **Segurança da Informação defensiva e DevSecOps aplicada ao desenvolvimento e aprendizado**. Na prática, ele passou a cobrir todo o ciclo: aprender fundamentos e escolher trilha em cibersegurança, analisar vulnerabilidades em código e infraestrutura, validar controles com testes de segurança e revisar alterações antes da produção.

**Por quê:**
- Para ensinar o estudante a pensar em segurança desde o desenho da aplicação (*Security by Design*), e não só depois de um incidente.
- Para garantir análises consistentes e comparáveis usando a tríade **CID (Confidencialidade, Integridade e Disponibilidade)** e a matriz **Impacto × Probabilidade = Severidade**.
- Para manter uma postura estritamente defensiva e educacional (sem gerar *exploits* ou instruções de ataque, mas corrigindo falhas reais e alertando imediatamente sobre credenciais expostas).

---

## Arquivos criados ou alterados

- **Base de conhecimento:**
  - [security-basic.md](agent/knowledge/security-basic.md) *(preenchido — estava vazio)*: conceitos fundamentais de segurança, tríade CID, princípios básicos, boas práticas defensivas, matriz de risco (Impacto, Probabilidade e Severidade), comportamento por tipo de tarefa e fluxo de decisão.
- **Skills:**
  - [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) *(alterado e renomeado de `SKILL.MD`)*: integrado ao `security-basic.md`, ampliado para configurações e infraestrutura, com **template fixo comparável** (Impacto/CID, Probabilidade, Severidade) e regra para segredos expostos.
  - [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) *(alterado e renomeado de `README.MD`)*: alinhado ao fluxo com tríade CID e referências aos arquivos da skill.
  - [skills/vulnerability-analysis/examples/scenarios.md](skills/vulnerability-analysis/examples/scenarios.md) *(criado)*: cenários de teste de configuração insegura de API, `Dockerfile`, infraestrutura em nuvem/rede e controle positivo.
  - [skills/security-testing/SKILL.md](skills/security-testing/SKILL.md) e [README.md](skills/security-testing/README.md) *(criados)*: planejamento e implementação de testes de segurança defensivos locais (autenticação, autorização, validação de entrada e erros).
  - [skills/cybersecurity-path/SKILL.md](skills/cybersecurity-path/SKILL.md) e [README.md](skills/cybersecurity-path/README.md) *(criados)*: diagnóstico de perfil e trilha progressiva em cibersegurança (Fundamentos, AppSec, Blue Team ou Cloud/DevSecOps) conectada à DIO e ao `study-plan`.
  - [skills/devsecops-review/SKILL.md](skills/devsecops-review/SKILL.md) e [README.md](skills/devsecops-review/README.md) *(criados)*: revisão de `git diff` / Pull Requests antes do merge e da produção, com parecer padronizado (*Aprovado*, *Aprovado com ressalvas* ou *Bloqueado*).
- **Persona:**
  - [persona.md](agent/persona.md) *(não alterado)*: mantida a personalidade original de mentor paciente, claro, encorajador e direto em português do Brasil.
- **`AGENTS.md`:**
  - [AGENTS.md](AGENTS.md) *(alterado)*: registrado `agent/knowledge/security-basic.md` em **Base de conhecimento**, registradas as 4 skills de segurança na tabela **Skills** e adicionada a regra **Segurança defensiva** em **Limites e cuidados**.
- **Arquivos de apoio e CI também atualizados/criados:**
  - [README.md](README.md) *(alterado)*: adicionadas as 4 skills, modelos de prompt prontos e atualização da árvore de estrutura do projeto.
  - [security-check.yml](.github/workflows/security-check.yml) *(criado)*: pipeline GitHub Actions em `pull_request` e `push` na `main` (checagem de arquivos sensíveis no Git, validação de `SKILL.md` e SAST Python com Bandit em `agent/`).
  - [app.py](agent/app.py) *(atualizado)*: completado como exemplo de referência seguro com `autenticar_usuario`, `PBKDF2_ITERATIONS = 600_000`, `hmac.compare_digest` e fechamento garantido da conexão.
  - [.gitignore](.gitignore) *(alterado)*: adicionadas regras para ignorar `*.db`, `*.sqlite*`, `.env`, `.env.*` (mantendo `!.env.example`), `__pycache__/` e `*.pyc`.

---

## Como rodar o agente no harness e a melhoria escolhida

**Como rodar no harness:**
1. Instale um harness compatível com o padrão `AGENTS.md` (como **Google Antigravity**, recomendado na seção [Comece em 3 passos](#-comece-em-3-passos), ou Claude Code, Codex, OpenCode ou Hermes).
2. Abra diretamente a pasta [dio-agent-now](https://github.com/hyaname/dio-agent-now) no harness (a pasta onde está o `AGENTS.md` — no Claude Code ele é carregado via [CLAUDE.md](CLAUDE.md)). Não abra apenas a pasta pai, para garantir que o harness leia `AGENTS.md` automaticamente ao iniciar.
3. Converse normalmente ou use um dos modelos de prompt da seção [Modelos de prompt](#-modelos-de-prompt) (por exemplo, pedindo análise de um `Dockerfile`, criação de testes de segurança, montagem de trilha em cibersegurança ou revisão DevSecOps do `git diff`).

**Melhoria escolhida:**
- Em vez de deixar apenas uma skill isolada de revisão de código, escolhemos **padronizar e conectar toda a jornada de segurança e DevSecOps**:
  - **Comparabilidade:** travar um formato único de análise com **Impacto (CID) × Probabilidade = Severidade** e validá-lo com cenários de configuração e infraestrutura ([scenarios.md](skills/vulnerability-analysis/examples/scenarios.md)).
  - **Ciclo completo no fluxo de desenvolvimento:** unir trilha de estudos (`cybersecurity-path`), análise de riscos (`vulnerability-analysis`), validação por testes (`security-testing`) e portão pré-produção (`devsecops-review` + workflow em `.github/workflows/security-check.yml`).

---

# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/hyaname/dio-agent-now.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent-now`; pelo .zip, `dio-agent-now-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Identifica falhas de segurança, explica riscos e ensina boas práticas de correção e prevenção | "Pode revisar este código para ver se tem vulnerabilidades?" |
| [Testes de segurança](skills/security-testing/SKILL.md) | Ajuda a planejar e criar testes defensivos para validar login, permissões e entradas | "Como testo se minha API bloqueia acesso de outro usuário?" |
| [Trilha em cibersegurança](skills/cybersecurity-path/SKILL.md) | Ajuda a escolher uma especialidade em cibersegurança e montar um roadmap progressivo | "Quero começar em cibersegurança, por onde começo na DIO?" |
| [Revisão DevSecOps](skills/devsecops-review/SKILL.md) | Revisa alterações (`git diff` ou PR) antes do merge e da produção com parecer de risco | "Revisa meu `git diff` antes de eu subir para a `main`." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Quero revisar este código ou configuração em busca de vulnerabilidades.
- Contexto: [ex: projeto pessoal, exercício de estudo, Desafio da DIO]
- Linguagem ou tecnologia: [ex: Python com SQLite, Node.js, HTML/JS, Dockerfile]
- Minha dúvida ou foco: [ex: verificar falhas de segurança no login e aprender como corrigir]
- Código ou configuração:
[cole aqui apenas o trecho relevante, sem senhas ou chaves reais]
```

**🧪 Testes de segurança**

```
Quero criar testes de segurança defensivos para o meu projeto.
- O que estou testando: [ex: rota de login, controle de acesso da API, formulário]
- Stack e ferramenta de teste: [ex: Python + pytest, Node.js + Jest]
- Ambiente: local / projeto próprio
```

**🔐 Trilha em cibersegurança**

```
Quero montar uma trilha de estudos em cibersegurança na DIO.
- Minha base atual em tecnologia: [nunca estudei TI, conheço o básico, já programo/trabalho com infra]
- Área que mais me interessa: [Fundamentos, AppSec, Blue Team/SOC, Cloud/DevSecOps, ainda não sei]
- Tempo disponível: [ex: 5 horas por semana]
```

**⚙️ Revisão DevSecOps**

```
Quero fazer uma revisão DevSecOps antes de subir minhas alterações.
- Onde estão as mudanças: [ex: git diff local, arquivos alterados, Pull Request]
- Objetivo da alteração: [ex: nova rota de cadastro, ajuste de Dockerfile]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-now/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── .github/
│   └── workflows/           Pipeline de checagem DevSecOps (CI)
├── agent/
│   ├── app.py               Exemplo de referência de cadastro e login seguro
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           Base de conhecimento do agente (DIO e segurança)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
