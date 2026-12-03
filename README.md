# Uniderp Brand Intelligence

Projeto de Engenharia de Dados e Inteligência Artificial para análise de percepção de marca no setor educacional.

## Sobre o projeto

Trabalho com marketing digital no setor educacional e, durante meus estudos em Engenharia de Dados, comecei a pensar em como poderia utilizar programação para resolver problemas que fazem parte do meu dia a dia profissional.

Escolhi a Uniderp, instituição do grupo Cogna Educação, para estudar o que alunos e potenciais candidatos comentam sobre a universidade no YouTube.

A proposta foi automatizar a coleta dessas informações, organizar os dados e investigar assuntos que poderiam ajudar nas estratégias de comunicação, captação de alunos e reputação da instituição.

## Tecnologias utilizadas

- Python
- Pandas
- Requests
- YouTube Data API v3
- Matplotlib
- Ollama
- Qwen 2.5
- Python-dotenv
- Git e GitHub
- CSV e JSON

## Arquitetura do projeto

```mermaid
flowchart TD
    A[YouTube Data API] --> B[Extração com Python]
    B --> C[Tratamento com Pandas]
    C --> D[Armazenamento em CSV]
    D --> E[Análise exploratória]
    E --> F[Indicadores]
    F --> G[Visualização com Matplotlib]
    D -.-> H[Módulo experimental de IA]
    H --> I[Ollama + Qwen 2.5]
    I --> J[Sentimento, tema e resumo]
```

O projeto também possui um módulo de processamento de textos utilizando Python, Ollama e Qwen 2.5.

## Desenvolvimento

### 1. Extração dos dados

Utilizei a API do YouTube para buscar vídeos relacionados à Uniderp. Como meu interesse era analisar conteúdos publicados por terceiros, adicionei um filtro para excluir os resultados do canal oficial pelo nome.

Implementei a paginação para coletar mais resultados e, a partir dos IDs dos vídeos, realizei novas requisições para buscar os comentários.

### 2. Tratamento dos dados

Após a extração, organizei os registros em DataFrames utilizando Pandas.

Durante essa etapa, foram realizadas as seguintes operações:

- Remoção de registros duplicados.
- Tratamento de valores nulos.
- Padronização das datas de publicação.
- Remoção de comentários vazios.
- Preservação dos IDs dos vídeos e comentários.

Optei pelo armazenamento em CSV nesta primeira versão. Dessa forma, consigo trabalhar com os dados coletados sem precisar realizar novas requisições à API a cada execução.

### 3. Inteligência artificial

Utilizei o Ollama para executar localmente o modelo Qwen 2.5. A comunicação com o modelo é feita pelo Python por meio de requisições POST.

O módulo foi preparado para retornar três informações sobre cada texto:

- **Sentimento:** positivo, negativo, neutro ou misto.
- **Tema:** principal assunto abordado no comentário.
- **Resumo:** síntese do conteúdo analisado.

Escolhi um modelo local para evitar custos com APIs de inteligência artificial.

### 4. Análise e visualização

Utilizei Pandas para agrupar os registros e calcular os indicadores da base.

Com Matplotlib, gerei gráficos sobre a distribuição dos comentários por ano e os vídeos com maior quantidade de comentários coletados.

## Resultados

| Indicador | Resultado |
| :--- | ---: |
| Vídeos coletados | 108 |
| Comentários coletados | 54 |
| Vídeos distintos na base de comentários | 26 |
| Canais distintos | 24 |
| Registros duplicados após tratamento | 0 |
| Comentários publicados em 2026 | 16 |
| Comentários publicados entre 2024 e 2026 | 29 |

Os comentários foram publicados entre novembro de 2010 e novembro de 2026. Cerca de 54% dos registros coletados foram publicados entre 2024 e 2026.

Outro resultado interessante foi a concentração de comentários em três vídeos, que juntos representam 44,4% da base. Dois deles são sobre Medicina e o outro apresenta uma experiência pessoal com a Uniderp.

## O que encontrei nos dados

### Interesse em ingressar na Uniderp

Encontrei comentários de pessoas interessadas em estudar na instituição e que buscavam informações sobre cursos e experiências de outros alunos.

Um dos casos foi o interesse em cursar Medicina Veterinária, principalmente pela possibilidade de trabalhar com animais de grande porte.

Esse tipo de dúvida pode ajudar a equipe de marketing a identificar quais informações sobre os cursos merecem mais espaço nas campanhas de captação.

### Reputação da instituição

Um dos comentários que chamou minha atenção foi de uma pessoa interessada em estudar na Uniderp, mas que demonstrava insegurança por conta de avaliações negativas encontradas na internet.

Na prática, essa percepção pode se tornar uma barreira na decisão de matrícula. Uma possibilidade seria trabalhar conteúdos com depoimentos de alunos, experiências acadêmicas e informações sobre a estrutura da universidade.

### Formação e mercado de trabalho

Também encontrei comentários relacionados a professores, formação acadêmica, remuneração e possibilidades de atuação profissional.

São assuntos que podem ser considerados na produção de conteúdos para candidatos que ainda estão decidindo qual curso ou instituição escolher.

## Problemas encontrados na coleta

Durante a análise, percebi que alguns resultados retornados pela API não tinham relação com a universidade.

Havia vídeos com termos semelhantes ao nome Uniderp, comentários políticos e interações genéricas que pouco contribuíam para o objetivo do projeto.

Esse foi um dos aprendizados mais interessantes do desenvolvimento. A busca por uma palavra-chave não garante que todos os registros coletados sejam úteis para a análise.

Em uma próxima versão, pretendo melhorar essa filtragem para trabalhar com uma base mais relevante.

## Estrutura do projeto

```text
uniderp-brand-intelligence/
    |
    +-- src/
    |   +-- __init__.py
    |   +-- extract.py
    |   +-- analise_ia.py
    |   +-- indicadores.py
    |   +-- relatorio.py
    |
    +-- main.py
    +-- .env.example
    +-- .gitignore
    +-- requirements.txt
    +-- README.md
    +-- LICENSE
```

| Arquivo | Função |
| :--- | :--- |
| `main.py` | Extração, tratamento e armazenamento |
| `extract.py` | Código inicial de extração |
| `analise_ia.py` | Integração com o modelo de linguagem |
| `indicadores.py` | Cálculo dos indicadores |
| `relatorio.py` | Geração dos gráficos |
| `requirements.txt` | Dependências do projeto |
| `.gitignore` | Exclusão de credenciais e arquivos locais |

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/higoraoliveira4/uniderp-brand-intelligence.git
```

### 2. Acessar a pasta do projeto

```bash
cd uniderp-brand-intelligence
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as credenciais

Crie um arquivo `.env` com base no `.env.example` e adicione sua chave da API do YouTube.

```env
YOUTUBE_API_KEY=sua_chave
```

### 5. Executar o pipeline ETL

```bash
python main.py
```

### 6. Consultar os indicadores

```bash
python src/indicadores.py
```

### 7. Gerar os gráficos

```bash
python src/relatorio.py
```

### 8. Configurar o modelo de linguagem local

Instale o Ollama e execute:

```bash
ollama pull qwen2.5:1.5b
```

## Limitações

A quantidade de comentários coletados ainda é pequena para determinar a percepção geral sobre a Uniderp.

Existem também comentários antigos na base. Uma reclamação sobre infraestrutura publicada há vários anos, por exemplo, pode não corresponder à situação atual da instituição.

A integração com o modelo de linguagem foi testada localmente, mas a classificação automatizada dos comentários reais ainda precisa ser validada conforme as políticas da API do YouTube.

Os resultados apresentados são provenientes da revisão exploratória da base coletada.

## Próximos passos

- [ ] Armazenamento dos dados em PostgreSQL.
- [ ] Melhoria dos filtros de relevância.
- [ ] Aprimoramento da classificação de sentimentos.
- [ ] Coleta incremental de novos registros.
- [ ] Implementação de testes automatizados.
- [ ] Automação do pipeline.
- [ ] Desenvolvimento de um dashboard.
- [ ] Integração com outras fontes de dados.

## Segurança e privacidade

As credenciais e os arquivos com os comentários coletados são mantidos localmente e não fazem parte do repositório público.

Este é um projeto pessoal, desenvolvido para fins de estudo com auxílio de IA. Não representa uma ferramenta oficial da Cogna Educação ou da Uniderp.

## Considerações finais

Minha intenção com este projeto foi aplicar os conhecimentos que venho adquirindo em Engenharia de Dados a um problema próximo da minha realidade profissional.

Ainda existem melhorias a serem feitas, principalmente na qualidade dos dados coletados e na classificação dos comentários. Pretendo continuar desenvolvendo o projeto conforme avanço nos estudos de Python, SQL, bancos de dados e automação de pipelines.

## Licença

Este projeto está disponibilizado sob a licença MIT. Consulte o arquivo `LICENSE` para mais informações.
