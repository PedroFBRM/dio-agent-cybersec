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

- **Com Git:** no terminal, rode `git clone https://github.com/PedroFBRM/dio-agent-cybersec.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent-cybersec`; pelo .zip, `dio-agent-cybersec-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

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
| [Análise de vulnerabilidade](skills/vulnerability-analysis/SKILL.md) | Analisa vulnerabilidades em código ou infraestrutura, avalia risco e orienta a correção | "Esse código tem falha de segurança? Me ajuda a corrigir." |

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

---

## 🔒 Especialização em Cibersegurança

Esta versão do DIO Agent foi especializada para conduzir análises de segurança como um profissional de AppSec faria. Em vez de entregar a resposta pronta, o agente entende o contexto, avalia o risco e orienta a correção — do mesmo jeito que a Expert Isadora demonstra nas aulas.

### O que foi criado ou alterado

| Arquivo | O que faz |
|---------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro passo a passo que o agente segue ao analisar vulnerabilidades: levanta contexto, identifica a falha, avalia risco (impacto × probabilidade = severidade) e orienta a correção |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explica a skill para pessoas: o que ela faz, quando usar e limitações intencionais |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CIA, OWASP Top 10, SQL Injection em detalhe e boas práticas defensivas |
| [`agent/persona.md`](agent/persona.md) | Trecho adicionado descrevendo a postura do agente em análises de segurança |
| [`AGENTS.md`](AGENTS.md) | Skill adicionada à tabela, `security-basics.md` adicionado à base de conhecimento e regra "contexto antes de comandos" nos limites do agente |
| [`app.py`](app.py) | Código de teste com `login_vulnerable` (concatenação direta — SQL Injection) e `login_safe` (consulta parametrizada) |

### Como rodar o agente

1. Instale o Hermes seguindo a documentação oficial;
2. No terminal, navegue até esta pasta (`dio-agent-cybersec`);
3. Rode `hermes` **dentro desta pasta** — aberto em outro lugar, ele não encontra os arquivos;
4. Teste com o `app.py`:

```
Atue como especialista em AppSec e analise o arquivo app.py deste projeto.
É um laboratório meu, rodando só na minha máquina.
Encontre a falha, explique como ela é explorada, cite a técnica do MITRE ATT&CK e me oriente na correção.
```

Para ver a falha acontecendo fora do agente, rode `python app.py`: a versão vulnerável aceita a senha `' OR '1'='1` e a versão corrigida recusa.

### A melhoria escolhida: análise sempre no mesmo formato

A skill instrui o agente a fechar a avaliação de risco numa ficha fixa por vulnerabilidade (onde está, o que afeta na tríade CIA, impacto, probabilidade e severidade), antes de sugerir qualquer correção. Assim dá para comparar casos diferentes lado a lado. O formato está na etapa 4 do [`SKILL.md`](skills/vulnerability-analysis/SKILL.md).

### Exemplo de prompt para testar a skill

```
Estou rodando um servidor Ubuntu de laboratório, exposto na internet para testes.
Quero saber se a configuração está segura. Por onde começo?
```

O agente deve perguntar o contexto (serviços rodando, versão do sistema, quais portas abertas) antes de sugerir qualquer comando.

Todos os testes usam apenas código e servidores próprios, de laboratório.

### Evidências

Os prints foram feitos no Hermes, com o modelo gratuito `solar-mini4:free`.

**Análise do `app.py`:** o agente aponta a função vulnerável, explica a exploração, executa o laboratório e cita o MITRE ATT&CK (T1190) e o OWASP (A03).

![Análise do app.py, parte 1](images/analise-app-py_1.png)

![Análise do app.py, parte 2](images/analise-app-py_2.png)

**Validação da correção:** nova varredura sobre a consulta parametrizada. O SQL Injection foi mitigado, e o agente lista o que ainda sobra, como a senha em texto puro.

![Validação da correção](images/validacao-correcao.png)

**Perguntas de contexto:** no cenário do servidor Ubuntu, o agente pergunta sobre o ambiente antes de sugerir qualquer comando.

![Perguntas de contexto](images/perguntas-de-contexto.png)

**Antes do ajuste:** na primeira tentativa, o mesmo prompt recebeu uma lista de comandos, como num chat genérico. A regra de contexto estava só no `SKILL.md`, e o modelo respondeu sem abrir a skill. A correção foi levar a regra para o `AGENTS.md`, que o harness carrega sempre.

![Resposta antes do ajuste](images/antes-do-ajuste.png)

**Limitação conhecida:** nesses prints o agente não apresentou a ficha de impacto, probabilidade e severidade por conta própria. Com um modelo pequeno, pode ser preciso pedir a avaliação de risco explicitamente.

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-cybersec/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── app.py                   Código de teste com SQL Injection (educativo)
├── images/                  Prints de evidência dos testes
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/
│       ├── dio-platform.md        O que é a DIO
│       ├── learning-experiences.md Tipos de experiência educacional
│       └── security-basics.md     Fundamentos de segurança (novo)
├── skills/
│   ├── vulnerability-analysis/    Skill de análise de vulnerabilidade (nova)
│   │   ├── SKILL.md               Roteiro que o agente segue
│   │   └── README.md              Explicação para pessoas
│   └── ...                        Outras skills originais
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
