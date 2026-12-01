# Testes End-to-End (E2E) com Selenium e Python

Este documento descreve o passo a passo para configurar o ambiente, estruturar e executar testes automatizados End-to-End (E2E) utilizando **Python**, **Selenium** e **Pytest**.

---

## 📋 Pré-requisitos

* **Python 3.15.2** instalado na máquina.
* **Pytest-html 4.2.0** instalado na máquina.
* **Pytest 9.2.0** instalado na máquina.
* **Selenium 4.54.0** instalado na máquina.
* Navegador compatível instalado (ex: Google Chrome, Firefox ou Edge).

---

## 🚀 Passo a Passo

### 1. Prepare o ambiente

Crie e ative um ambiente virtual para isolar as dependências do projeto e instale o `selenium` e o `pytest`:

```bash
python -m venv venv

# Ativação no Linux/macOS:
source venv/bin/activate

# Ativação no Windows:
venv\Scripts\activate

# Instalação das dependências:
pip install -r requirements.txt
```

---

## ⚙️ Configuração do Pytest (`pytest.ini`)

O projeto utiliza um arquivo `pytest.ini` na raiz para padronizar as opções de execução dos testes e gerar o relatório visual automaticamente sempre que o comando `pytest` for executado:

```ini
[pytest]
addopts = -v --html=relatorio.html --self-contained-html
```

---

## 🧪 Cenários de Teste Cobertos

Os testes automatizados validam os principais fluxos da aplicação de demonstração **Sauce Demo** (`https://www.saucedemo.com/`):

### 1. Jornada Completa de Compra (Fluxo Feliz)
* **Objetivo:** Garantir que um usuário padrão consiga realizar todo o ciclo de compra na loja.
* **Credenciais:** `standard_user` / `secret_sauce`
* **Etapas validadas:**
  1. Login com sucesso na plataforma.
  2. Adição de dois produtos ao carrinho (*Sauce Labs Backpack* e *Sauce Labs Bike Light*) e validação do contador no ícone do carrinho (`2`).
  3. Conferência dos itens listados na tela do carrinho.
  4. Preenchimento dos dados de entrega no checkout.
  5. Validação do resumo financeiro (subtotal, impostos e valor total).
  6. Finalização do pedido e exibição da confirmação (`Thank you for your order!`).

### 2. Tentativa de Login com Usuário Bloqueado (Fluxo Negativo)
* **Objetivo:** Assegurar que contas bloqueadas sejam impedidas de acessar o sistema e recebam o feedback adequado.
* **Credenciais:** `locked_out_user` / `secret_sauce`
* **Etapas validadas:**
  1. Tentativa de autenticação na página inicial.
  2. Permanência na URL de login sem redirecionamento para o catálogo.
  3. Exibição da mensagem de erro esperada: `Epic sadface: Sorry, this user has been locked out.`

---

## ▶️ Executando os Testes

Com o ambiente virtual ativado, execute o comando abaixo na raiz do projeto:

```bash
pytest -v
```