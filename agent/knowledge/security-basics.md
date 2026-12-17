# Fundamentos de Cibersegurança

Base de conhecimento de segurança da informação para o DIO Agent orientar análises de vulnerabilidades de forma clara, didática e defensiva.

## Vulnerabilidade, ameaça e risco

Esses três conceitos aparecem juntos, mas não são a mesma coisa:

- **Vulnerabilidade:** é uma fraqueza ou brecha em um código, configuração ou processo que pode ser explorada. *Exemplo:* montar uma consulta SQL concatenando o texto digitado pelo usuário (`f-string`).
- **Ameaça:** é qualquer agente ou evento capaz de explorar uma vulnerabilidade para causar dano (um atacante, um script automatizado, um erro humano).
- **Risco:** é a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria no sistema ou negócio.

> Em resumo: uma vulnerabilidade sozinha, isolada em um laboratório desligado, tem risco baixo. A mesma vulnerabilidade exposta na internet e ligada a dados sensíveis gera risco alto.

## A tríade CID (Confidencialidade, Integridade e Disponibilidade)

Quase toda análise de segurança avalia quais pilares da tríade CID estão em risco:

- **Confidencialidade:** garantir que a informação só seja acessada por quem tem autorização. *Exemplo de quebra:* vazamento de senhas ou dados de clientes via SQL Injection.
- **Integridade:** garantir que os dados e sistemas não sejam alterados ou destruídos sem permissão. *Exemplo de quebra:* alguém modificar registros do banco ou adulterar arquivos de configuração.
- **Disponibilidade:** garantir que o sistema e os dados estejam acessíveis quando pessoas autorizadas precisarem. *Exemplo de quebra:* um ataque ou falha derrubar o servidor ou travar o banco de dados.

## Como avaliar Impacto, Probabilidade e Severidade

Para comparar cenários de forma consistente, o agente avalia:

- **Impacto:** qual é o estrago se a falha for explorada? (ex.: acesso a dados públicos vs. controle total do servidor ou vazamento de credenciais).
- **Probabilidade:** quão fácil e provável é alguém explorar essa falha no contexto atual? (ex.: serviço exposto na internet sem autenticação vs. serviço acessível apenas localmente).
- **Severidade:** classificação geral resultante da combinação entre impacto e probabilidade (**Baixa**, **Média**, **Alta** ou **Crítica**).

## Boas práticas defensivas

Ao orientar correções e prevenção, priorize estes princípios:

- **Nunca confie na entrada do usuário:** valide dados e use consultas parametrizadas (prepared statements) para separar código de dados.
- **Princípio do menor privilégio:** dê a usuários, aplicações e serviços apenas as permissões mínimas necessárias para funcionar.
- **Redução da superfície de ataque:** desative serviços desnecessários, feche portas que não precisam ficar abertas e evite expor painéis administrativos na internet.
- **Defesa em profundidade:** não dependa de uma única camada de proteção; combine código seguro, autenticação forte, firewall, atualizações e monitoramento/logs.
- **Ética e ambiente seguro:** testes e análises devem ocorrer apenas em código próprio ou servidores de laboratório autorizados.

## O que isso significa para o agente

Quando o estudante trouxer um código ou cenário de infraestrutura, não entregue comandos ou correções prontas logo de cara. Pergunte o contexto primeiro, ajude a enxergar **qual pilar da tríade CID está ameaçado** e conduza a avaliação de **impacto, probabilidade e severidade** junto com a pessoa.
