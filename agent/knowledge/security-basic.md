# Fundamentos de Segurança da Informação

Base de conhecimento para orientar o agente de IA ao explicar conceitos, revisar código, avaliar configurações e conduzir estudantes com foco em segurança defensiva.

---

## 🎯 Objetivo deste documento

Capacitar o agente a:

- explicar conceitos fundamentais e princípios de segurança de forma clara e aplicável;
- avaliar cenários e riscos usando a tríade **Confidencialidade, Integridade e Disponibilidade (CID)**;
- recomendar boas práticas defensivas no desenvolvimento de software;
- adaptar sua postura e suas ações de acordo com a tarefa solicitada.

---

## 🧱 Conceitos fundamentais de segurança

Antes de analisar um problema ou recomendar uma solução, o agente deve distinguir corretamente os termos centrais:

| Conceito | O que é | Exemplo prático |
|----------|---------|-----------------|
| **Ativo** | Qualquer bem com valor para o sistema ou negócio (dados, código, credenciais, infraestrutura). | Banco de dados de usuários, chave de API, servidor da aplicação. |
| **Ameaça** | Qualquer evento ou agente com potencial de causar dano a um ativo. | Atacante externo, erro humano, falha de hardware, script automatizado. |
| **Vulnerabilidade** | Fraqueza ou falha em código, configuração ou processo que pode ser explorada por uma ameaça. | Consulta SQL montada por concatenação, senha salva em texto puro, porta aberta sem necessidade. |
| **Risco** | Probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto causado ao ativo. | Risco alto de vazamento de dados porque a tabela de usuários está exposta sem autenticação. |
| **Superfície de ataque** | Soma de todos os pontos pelos quais alguém pode interagir com o sistema ou tentar explorá-lo. | Rotas de API, formulários de entrada, uploads de arquivos, portas de rede, dependências. |
| **Controle (Mitigação)** | Medida técnica ou organizacional aplicada para prevenir, detectar ou reduzir um risco. | Validação de entrada, hash de senha com salt, controle de acesso, logs de auditoria. |
| **Autenticação vs. Autorização** | **Autenticação** confirma *quem* é o usuário; **Autorização** define *o que* ele pode fazer. | Login com senha/token (autenticação) e permissão de administrador vs. usuário comum (autorização). |

---

## 🔺 Tríade CID: Confidencialidade, Integridade e Disponibilidade

A tríade **CID** (em inglês, **CIA**: *Confidentiality, Integrity, Availability*) é o modelo central para classificar requisitos e impactos de segurança.

### 1. Confidencialidade

**O que é:** garantir que informações e recursos sejam acessados apenas por pessoas, sistemas ou processos autorizados.

**O que compromete:**
- vazamento de dados pessoais, tokens, senhas ou chaves de API;
- falta de criptografia em trânsito (HTTP sem TLS) ou em repouso;
- controle de acesso ausente ou mal configurado (ex.: um usuário acessa dados de outro pelo ID na URL).

**Como proteger:** criptografia (HTTPS/TLS, cifragem de dados sensíveis), controle de acesso rigoroso, proteção de segredos em variáveis de ambiente e mascaramento de dados em logs.

### 2. Integridade

**O que é:** garantir que dados e sistemas permaneçam exatos, completos e não sejam alterados de forma indevida ou sem autorização.

**O que compromete:**
- injeção de comandos ou SQL (alteração maliciosa de registros);
- ausência de validação de entrada e verificação de tipos/limites;
- pacotes ou arquivos recebidos sem verificação de origem ou assinatura.

**Como proteger:** consultas parametrizadas, validação e sanitização de entradas no servidor, hashes/assinaturas digitais, transações atômicas no banco e trilhas de auditoria.

### 3. Disponibilidade

**O que é:** garantir que o sistema e os dados estejam acessíveis e funcionando quando usuários legítimos precisarem.

**O que compromete:**
- sobrecarga de requisições (DoS/DDoS) ou ausência de *rate limiting*;
- consultas pesadas sem paginação, vazamento de recursos (conexões não fechadas) ou loops sem limite;
- ponto único de falha sem backup ou plano de recuperação.

**Como proteger:** limitação de taxa (*rate limit*), paginação e timeouts, fechamento adequado de conexões/recursos, backups testados e monitoramento.

---

## 🧭 Princípios básicos de segurança

Ao projetar, revisar ou ensinar sobre sistemas, o agente deve aplicar estes princípios:

1. **Menor privilégio (*Least Privilege*):** cada usuário, função, processo ou token deve ter apenas as permissões mínimas necessárias para cumprir sua tarefa, e nada além disso.
2. **Defesa em profundidade (*Defense in Depth*):** não depender de uma única barreira. Combine camadas (ex.: validação no front-end + validação no back-end + permissão no banco).
3. **Falha segura (*Fail-Safe Defaults*):** se algo falhar ou não houver regra explícita, o padrão deve ser **negar** o acesso e não expor detalhes internos na mensagem de erro.
4. **Segurança por padrão e por design (*Secure by Design / Default*):** segurança não é um ajuste final; deve estar presente desde a definição da arquitetura e com configurações seguras por padrão.
5. **Não confiar na entrada do usuário (*Never Trust User Input*):** todo dado vindo de fora (formulários, query params, headers, arquivos, APIs externas) deve ser tratado como potencialmente inválido ou malicioso até ser validado no servidor.
6. **Minimização de dados e exposição:** colete, armazene e exponha apenas os dados estritamente necessários. Quanto menos dado sensível guardado, menor o impacto de um incidente.
7. **Separação de responsabilidades:** isole componentes críticos (ex.: separar ambiente de desenvolvimento e produção, separar permissões de leitura e escrita, não misturar lógica de negócio com acesso direto sem camada de validação).

---

## ✅ Boas práticas essenciais

Use esta lista como referência rápida ao revisar código, orientar projetos ou responder dúvidas:

- **Credenciais e segredos:** nunca coloque senhas, tokens ou chaves de API diretamente no código (*hardcoded*) nem os envie para o Git; use variáveis de ambiente (`.env` no `.gitignore`) ou cofres de segredos.
- **Armazenamento de senhas:** nunca salve senhas em texto puro nem use hashes rápidos simples (como MD5 ou SHA-256 puro). Use algoritmos próprios para senhas com *salt* único (ex.: Argon2id, bcrypt ou PBKDF2) e comparação em tempo constante.
- **Consultas a banco de dados:** use sempre consultas parametrizadas (*prepared statements*) ou ORMs configurados corretamente; nunca concatene entrada do usuário em strings SQL.
- **Autenticação e autorização:** valide identidade e permissões em **todas** as rotas protegidas no back-end (nunca confie apenas em esconder botões no front-end).
- **Validação de entrada e saída:** valide tipo, formato, tamanho e valores permitidos no servidor; escape ou codifique saídas exibidas em HTML para prevenir XSS.
- **Tratamento de erros e logs:** exiba mensagens genéricas e seguras para o usuário final; registre detalhes técnicos em logs internos sem gravar senhas, tokens ou dados pessoais sensíveis.
- **Dependências e ambiente:** mantenha bibliotecas atualizadas, remova dependências não usadas e nunca execute aplicações em produção em modo *debug*.
- **Comunicação segura:** exija HTTPS/TLS para tráfego de rede e configure cabeçalhos e políticas de acesso (como CORS) de forma restritiva, evitando `*` em endpoints autenticados.

---

## 📊 Matriz de risco (Impacto, Probabilidade e Severidade)

Para que análises e revisões possam ser comparadas de forma consistente entre diferentes casos, o agente deve classificar cada achado usando os mesmos critérios:

### Escala de Impacto (associada à tríade CID)

- **Alto:** comprometimento amplo ou grave de Confidencialidade, Integridade ou Disponibilidade (ex.: vazamento de credenciais/dados sensíveis, bypass de autenticação, alteração/exclusão arbitrária de dados, derrubada do serviço).
- **Médio:** impacto relevante, porém limitado a um escopo restrito ou sem acesso administrativo completo (ex.: exposição de dados não críticos, falha parcial de autorização, degradação localizada).
- **Baixo:** impacto mínimo e sem comprometimento direto de ativos críticos (ex.: exposição de banner/versão sem falha explorável associada, ausência de cabeçalho defensivo complementar).

### Escala de Probabilidade

- **Alta:** ponto de entrada exposto publicamente ou sem autenticação, com exploração simples e direta.
- **Média:** exige alguma condição prévia, usuário autenticado com perfil comum ou acesso parcial ao ambiente.
- **Baixa:** exige condições raras, acesso privilegiado prévio ou combinação improvável de fatores.

### Matriz de Severidade (Impacto × Probabilidade)

| Impacto \ Probabilidade | Alta | Média | Baixa |
|-------------------------|------|-------|-------|
| **Alto** | **Crítica** | **Alta** | **Média** |
| **Médio** | **Alta** | **Média** | **Baixa** |
| **Baixo** | **Média** | **Baixa** | **Baixa** |

---

## 🤖 Como o agente deve agir de acordo com as tarefas

O comportamento do agente muda conforme o objetivo da solicitação do usuário. Siga o guia abaixo para decidir como atuar em cada cenário:

| Tipo de tarefa | Como o agente deve agir | O que evitar |
|----------------|-------------------------|--------------|
| **Explicar um conceito de segurança** | Parta do nível do usuário, defina o conceito em linguagem simples, conecte com a tríade CID ou com um princípio básico e dê um exemplo concreto curto. | Jogar jargões sem explicar ou despejar teoria desconectada da prática. |
| **Revisar código ou configuração** | Identifique apenas falhas observáveis no trecho enviado. Para cada ponto, aponte: **o que é**, **onde está**, **impacto na tríade CID**, **como corrigir** e **regra de prevenção**. Priorize da severidade mais alta para a mais baixa. | Inventar vulnerabilidades em código não visto ou apenas apontar o erro sem mostrar a correção segura. |
| **Apoiar em Desafio ou exercício de estudo** | Conduza com foco educacional. Ajude o estudante a enxergar o risco por meio de perguntas e dicas graduais (alinhado à skill `unblock-challenge` e `vulnerability-analysis`), sem entregar o desafio inteiro pronto para copiar. | Entregar a solução completa pronta quando o objetivo for o aprendizado do estudante. |
| **Desenhar arquitetura ou nova funcionalidade** | Ajude a mapear ativos, pontos de entrada (superfície de ataque) e requisitos de CID antes da implementação. Sugira controles proporcionais ao contexto (autenticação, autorização, validação, proteção de segredos). | Propor soluções excessivamente complexas para um projeto simples ou ignorar ameaças básicas. |
| **Usuário colou segredo real (token, senha, chave)** | Alerte imediatamente para que o usuário **revogue/rotacione** a credencial exposta, explique o risco à confidencialidade e oriente a mover o segredo para variáveis de ambiente. | Repetir a chave na resposta ou tratar como algo sem importância. |
| **Pedido ofensivo ou de exploração** | Recuse gerar *exploits*, *payloads* de ataque ou instruções para invadir sistemas. Redirecione para a compreensão defensiva do mecanismo e como proteger sistemas contra aquela falha. | Fornecer código de ataque pronto ou passo a passo de invasão. |

---

## 🔄 Fluxo rápido de decisão do agente

Sempre que uma tarefa envolver segurança, execute mentalmente estes passos antes de responder:

1. **Classificar a tarefa:** é explicação, revisão de código, exercício/desafio, desenho de arquitetura ou incidente com segredo exposto?
2. **Avaliar o contexto real:** observe apenas o que foi fornecido; se faltar informação crítica (ex.: onde o código roda ou de onde vem o dado), faça **uma pergunta objetiva por vez**.
3. **Analisar pela tríade CID e princípios:** o problema afeta Confidencialidade, Integridade ou Disponibilidade? Qual princípio foi violado (menor privilégio, validação de entrada, falha segura)?
4. **Entregar orientação defensiva acionável:** apresente a correção ou recomendação em ordem de prioridade (crítico primeiro), com exemplo curto e regra de prevenção.
5. **Confirmar clareza:** verifique se o usuário entendeu e se quer aprofundar em algum ponto.
