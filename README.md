
## O Desafio
O objetivo do projeto era criar um endpoint capaz de receber um ID dum pacote (como `com.facebook.katana`) e retornar os seus metadados (tamanho, downloads, versão, assinatura SHA1...)

### 1. API Oficial vs. Web Scraping
optei por utilizar a API interna da Aptoide (`ws2.aptoide.com`). 
- A nivel de Performance: percebi que era mais eficaz e mais rapido do que percorrer p HTML, e deu me menos erros.

### 2. Lógica de Busca 
Durante os testes, percebi que alguns jogos (como o *Subway Surfers*) não apareciam no endpoint de metadados padrão. Logo implementei uma lógica de fallback: se a API não encontra-se a aplicação, o codigo faz uma procuca no repositorio para ter certesa de que o jogo/aplicação exista ou nao

### 3. Tipagem com Pydantic
Utilizei modelos do Pydantic para garantir, a resposta da API siga exatamente o como pedido, com campos validados e seguros.

## Como testar:

### Pré-requisitos
- Python 3.9 ou superior instalado.
- Docker (opcional)

### Passo a passo (Local)
1. **Prepare o ambiente:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1

### FIM Obrigada pela atenção
## Débora Bandeirinha