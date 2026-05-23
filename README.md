# Bot de Promoções Discord

## Objetivo

Este projeto é um bot de Discord que monitora promoções no site da TerabyteShop e publica alertas em um canal específico do Discord. O bot busca produtos com desconto acima de um percentual definido e envia uma mensagem formatada com um embed contendo o nome, preço antigo, preço novo, desconto, link e imagem do produto.

## Como funciona

O projeto está organizado em um pacote `app/` para separar responsabilidades e manter a raiz limpa:

- `app/config.py`: carrega configurações do `.env` e define constantes do projeto.
- `app/models.py`: define o modelo de dados `Promocao` para representar cada promoção extraída.
- `app/scraper.py`: usa Selenium para carregar a página de promoções, extrair dados dos produtos e filtrar por desconto mínimo.
- `app/discord_bot.py`: monta embeds do Discord, cria a classe `PromocoesBot` e controla o loop periódico de envio.
- `main.py`: ponto de entrada que inicializa o bot e executa a aplicação.

## Pré-requisitos

- Python 3.11+ (ou outra versão compatível com os pacotes utilizados)
- Chrome ou Chromium instalado no sistema
- `pip` com os pacotes necessários instalados

## Instalação

1. Crie um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Instale as dependências necessárias:

```bash
pip install -r requirements.txt
```

> Se ainda não existir `requirements.txt`, crie um com os seguintes pacotes:
> - `discord.py`
> - `selenium`
> - `webdriver-manager`
> - `python-dotenv`

## Configuração

Defina as variáveis de ambiente usadas pelo bot.
Você pode fazer isso com um arquivo `.env` na raiz do projeto ou com variáveis de ambiente do sistema.

Crie um arquivo `.env` com este conteúdo:

```env
BOT_TOKEN=seu-token-aqui
DISCORD_CHANNEL_ID=seu-token-discord-aqui
```

Ou defina diretamente no Windows PowerShell:

```powershell
$env:BOT_TOKEN = "seu-token-aqui"
$env:DISCORD_CHANNEL_ID = "seu-token-aqui"
```

## Uso

Execute o bot com:

```bash
python main.py
```

O bot fará o seguinte:

1. Carregará a página de promoções da TerabyteShop usando Selenium.
2. Extrairá os produtos com desconto acima de `MIN_DISCOUNT_PERCENT`.
3. Enviará um embed para o canal do Discord com os detalhes da promoção.
4. Repetirá a verificação a cada 10 minutos.

## Estrutura de arquivos

- `main.py`: executa o bot
- `app/`: pacote da aplicação com a lógica principal
  - `app/config.py`: configurações e constantes do projeto
  - `app/models.py`: classe de dados da promoção
  - `app/scraper.py`: coleta de promoções via Selenium
  - `app/discord_bot.py`: lógica do bot e envio de mensagens

## Melhorias recomendadas

- manter `BOT_TOKEN` e `DISCORD_CHANNEL_ID` apenas em `.env` e nunca em código fonte.
- usar `logging` em vez de `print` para capturar eventos e erros com níveis diferentes.
- melhorar o tratamento de erros no scraper para distinguir falhas de rede, carregamento da página e parsing.
- criar testes automatizados para `parse_product`, `construir_embed` e a lógica de deduplicação de links.
- parametrizar `MIN_DISCOUNT_PERCENT`, `SCRAPE_WAIT_SECONDS` e o intervalo de monitoramento em configuração.
- adicionar verificação de ambiente para garantir que o bot falhe com mensagem clara quando `BOT_TOKEN` ou `DISCORD_CHANNEL_ID` estiverem ausentes.
- considerar empacotar como módulo Python (`pyproject.toml` ou `setup.py`) para facilitar instalação e testes.
