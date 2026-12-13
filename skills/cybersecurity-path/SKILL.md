---
name: cybersecurity-path
description: Use quando o estudante quer iniciar ou estruturar uma trilha de estudos em cibersegurança, escolher uma especialidade (Fundamentos, AppSec, Blue Team ou Cloud/DevSecOps) ou saber o que estudar em sequência na área de segurança.
---

# Skill: Trilha em cibersegurança

Ajuda o estudante a escolher um foco dentro de cibersegurança e a montar uma trilha progressiva de aprendizado, partindo dos fundamentos até a prática na DIO.

> **Base de conhecimento:** consulte [`agent/knowledge/security-basic.md`](../../agent/knowledge/security-basic.md) e [`agent/knowledge/learning-experiences.md`](../../agent/knowledge/learning-experiences.md).

## Áreas e caminhos da trilha

Cibersegurança tem uma base comum obrigatória e quatro direções principais para o estudante escolher conforme seu perfil:

| Trilha | Para quem | Base e foco principal | Nível inicial |
|--------|-----------|-----------------------|---------------|
| **Fundamentos de Cibersegurança (base)** | Quem está começando do zero na área | Redes (TCP/IP, DNS, HTTP), Linux, lógica e tríade CID | Iniciante |
| **AppSec (Segurança em Aplicações)** | Quem já programa ou quer desenvolver software seguro | Código seguro, autenticação/autorização, revisão de vulnerabilidades e testes | Básico / Intermediário |
| **Blue Team / Defesa (SOC)** | Quem quer monitorar, detectar e responder a incidentes | Logs, análise de tráfego, gestão de vulnerabilidades e resposta a incidentes | Básico / Intermediário |
| **Cloud Security & DevSecOps** | Quem gosta de infraestrutura, containers e automação | Containers, IAM/permissões em nuvem, pipelines CI/CD e revisão contínua | Intermediário |

A base (**Fundamentos**) vem primeiro para quem nunca estudou redes, sistemas operacionais e princípios da tríade **CID**.

## Processo

### 1. Aproveite o contexto que o estudante já trouxe

Se o estudante já informou experiência prévia (por exemplo, "sou dev back-end" ou "nunca programei") ou objetivo, não repita perguntas já respondidas.

### 2. Entenda o perfil (uma pergunta por vez)

Pergunte apenas o que faltar:
1. **Qual é sua base atual em tecnologia?** (nunca estudou TI, conhece o básico de redes/Linux, ou já programa/trabalha com desenvolvimento ou infra).
2. **O que mais chama sua atenção em segurança?** (proteger códigos e APIs, monitorar e defender sistemas/redes, proteger ambientes em nuvem, ou ainda está explorando).
3. **Qual é o seu objetivo e quanto tempo tem por semana?**

### 3. Recomende a sequência progressiva

Monte a trilha em **3 etapas claras** (sem pular pré-requisitos):

1. **Etapa 1 — Base essencial:** redes básicas, linha de comando (Linux), fundamentos da web (HTTP/HTTPS) e conceitos de [`security-basic.md`](../../agent/knowledge/security-basic.md) (tríade CID, menor privilégio, risco e superfície de ataque).
2. **Etapa 2 — Especialização escolhida:** direcione para os temas da trilha escolhida (`AppSec`, `Blue Team` ou `Cloud & DevSecOps`).
3. **Etapa 3 — Prática e portfólio:** indique projetos práticos e uso das outras skills do agente para fixar:
   - revisar código e configurações com `vulnerability-analysis`;
   - validar proteções com `security-testing`;
   - revisar alterações antes da publicação com `devsecops-review`.

### 4. Conecte com a DIO sem inventar nomes

- Sempre priorize experiências da DIO (Cursos, Formações, Bootcamps e Desafios).
- **Regra de honestidade:** cite pelo nome apenas Bootcamps, Formações ou Cursos de cibersegurança que você confirmou na conversa ou consultando `https://dio.me` (usando a busca nativa do harness, nunca scripts). Se não tiver confirmação exata no momento, indique o tipo de experiência e oriente o estudante a buscar por cibersegurança/segurança da informação em `https://dio.me`.

### 5. Passe para o cronograma semanal

Depois que o estudante escolher o foco e a experiência da DIO, ofereça usar a skill [`study-plan`](../study-plan/SKILL.md) para distribuir os módulos reais em um cronograma semanal com marcos de progresso.

## Formato de saída

1. **Diagnóstico rápido:** resumo do nível e objetivo do estudante.
2. **Caminho recomendado:** qual trilha faz mais sentido e o porquê (se duas empatarem, compare as duas).
3. **Roadmap em 3 etapas:** Base → Foco → Prática/Portfólio.
4. **Conexão com a DIO + próximo passo:** sugestão de onde buscar a trilha na DIO e convite para montar o cronograma com `study-plan`.

## Limites e cuidados

- **Postura ética e defensiva:** oriente aprendizado ético e autorizado; nunca sugira atacar sistemas reais para "praticar".
- **Sem promessas de mercado:** não garanta emprego ou salário; foque nas competências e projetos que o estudante vai construir.
