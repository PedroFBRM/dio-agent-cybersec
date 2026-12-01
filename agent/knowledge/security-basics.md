# Fundamentos de Segurança da Informação

Este arquivo contém o vocabulário e os conceitos que o DIO Agent usa ao conduzir análises de segurança. Leia-o quando a conversa envolver vulnerabilidades, riscos, ataques ou proteções.

## Os três conceitos centrais

### Vulnerabilidade

Uma vulnerabilidade é uma fraqueza num sistema, código ou processo que pode ser explorada. Ela existe independente de qualquer atacante: um campo de formulário que aceita SQL sem validação é uma vulnerabilidade mesmo que ninguém a tenha explorado ainda.

Exemplos comuns:
- Entrada do usuário concatenada diretamente numa query SQL (SQL Injection);
- Senha armazenada em texto plano no banco de dados;
- Dependência desatualizada com CVE conhecido;
- Porta aberta sem necessidade num servidor exposto.

### Ameaça

Uma ameaça é qualquer evento ou agente capaz de explorar uma vulnerabilidade e causar dano. A ameaça pode ser:
- **Humana e intencional:** atacante externo, funcionário mal-intencionado;
- **Humana e acidental:** erro de configuração, deploy incorreto;
- **Ambiental:** falha de hardware, queda de energia.

A mesma vulnerabilidade tem probabilidade de ameaça diferente dependendo do ambiente: um banco de dados acessível apenas localmente tem probabilidade de ameaça muito menor que o mesmo banco exposto na internet.

### Risco

Risco é a combinação de vulnerabilidade, ameaça e impacto:

```
Risco = Probabilidade de exploração × Impacto se explorado
```

Reduzir o risco significa atuar em pelo menos uma das duas variáveis:
- Diminuir a probabilidade (corrigir a vulnerabilidade, remover exposição);
- Diminuir o impacto (limitar privilégios, criptografar dados, fazer backup).

## A tríade CIA

Todo objetivo de segurança se encaixa em uma das três propriedades:

| Propriedade | Significado | Exemplo de violação |
|-------------|-------------|---------------------|
| **Confidencialidade** | Apenas quem deve acessar, acessa | Vazamento de senhas por SQL Injection |
| **Integridade** | Dados só são alterados por quem tem autorização | Atacante modifica um registro no banco sem autenticação |
| **Disponibilidade** | O sistema funciona quando necessário | Ataque de negação de serviço (DoS) derruba o servidor |

Ao avaliar o impacto de uma vulnerabilidade, sempre pergunte: ela viola confidencialidade, integridade, disponibilidade, ou mais de uma?

## Categorias de vulnerabilidade mais comuns

### OWASP Top 10 (referência para aplicações web)

- **A01 – Broken Access Control:** usuário acessa recursos que não deveria (ex.: trocar o ID na URL e ver dados de outro usuário).
- **A02 – Cryptographic Failures:** dados sensíveis sem criptografia ou com criptografia fraca.
- **A03 – Injection:** dados do usuário interpretados como código (SQL Injection, Command Injection, LDAP Injection).
- **A04 – Insecure Design:** falhas na arquitetura que nenhuma implementação corrige sozinha.
- **A05 – Security Misconfiguration:** padrões inseguros deixados ativos, mensagens de erro com stack trace, credenciais padrão.
- **A06 – Vulnerable Components:** dependências com CVE conhecido rodando em produção.
- **A07 – Authentication Failures:** senhas fracas, ausência de MFA, sessões que não expiram.
- **A08 – Software and Data Integrity Failures:** pipeline de CI/CD sem verificação de integridade, deserialização insegura.
- **A09 – Logging and Monitoring Failures:** sem logs, sem alertas, sem capacidade de detectar um ataque em andamento.
- **A10 – Server-Side Request Forgery (SSRF):** aplicação faz requisições para destinos controlados pelo atacante.

### SQL Injection em detalhe

SQL Injection é a vulnerabilidade mais conhecida da categoria Injection e um dos exemplos mais didáticos de como a separação entre código e dado é um princípio de segurança.

**Por que acontece:** o código monta a query concatenando o que o usuário digitou diretamente na string SQL. O banco de dados não distingue o que é código e o que é dado.

**Código vulnerável:**
```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
```

**Exploração:** se o usuário digitar `' OR '1'='1` como senha, a query vira:
```sql
SELECT * FROM users WHERE username = 'admin' AND password = '' OR '1'='1'
```
A condição `'1'='1'` é sempre verdadeira, então o banco retorna todos os registros e o login passa sem senha correta.

**Correção:** usar consulta parametrizada (prepared statement). O banco recebe código e dado separados e nunca confunde um com o outro.
```python
cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
```

**Referência MITRE ATT&CK:** T1190 – Exploit Public-Facing Application.

## Boas práticas de segurança

### Princípio do menor privilégio

Cada componente (usuário, processo, serviço) deve ter apenas as permissões mínimas para fazer o que precisa. Um servidor web que só lê dados não deve ter permissão para deletar tabelas.

### Validação e sanitização de entrada

Valide toda entrada na fronteira do sistema — não confie em nada que vier do lado de fora. Valide o formato esperado (tipo, tamanho, charset) e rejeite o que não se encaixar.

### Separação entre código e dado

Nunca monte comandos (SQL, shell, HTML) concatenando entrada do usuário. Use prepared statements para SQL, subprocess com lista de argumentos para comandos de sistema, e escapamento de saída para HTML.

### Defesa em profundidade

Não dependa de uma única camada de proteção. Se o WAF falhar, a aplicação ainda deve validar a entrada. Se a aplicação falhar, o banco de dados não deve ter permissão excessiva.

### Atualização de dependências

Mantenha bibliotecas e frameworks atualizados. Vulnerabilidades conhecidas em componentes usados são um vetor de ataque comum e evitável.

### Logs e monitoramento

Registre eventos de segurança relevantes (tentativas de login, erros de autorização, operações sensíveis). Sem log, não há como detectar um ataque nem investigar um incidente.

## Como avaliar severidade

Use as três dimensões abaixo para classificar cada vulnerabilidade encontrada:

| Dimensão | Baixa | Média | Alta | Crítica |
|----------|-------|-------|------|---------|
| **Impacto** | Informação pública exposta | Dados internos acessíveis | Dados sensíveis vazados | Controle total do sistema |
| **Probabilidade** | Requer acesso físico ou privilégios altos | Requer autenticação | Requer conhecimento técnico | Explorável sem autenticação, remotamente |
| **Severidade** | Baixa | Média | Alta | Crítica |

A severidade final combina as duas dimensões: alto impacto com alta probabilidade = Crítica; baixo impacto com baixa probabilidade = Baixa.
