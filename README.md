# Testes End-to-End (E2E) com Selenium e Python

Este documento descreve o passo a passo para configurar o ambiente, estruturar e executar testes automatizados End-to-End (E2E) utilizando **Python**, **Selenium** e **Pytest**.

---

## 📋 Pré-requisitos

* **Python 3.8+** instalado na máquina.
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

> **Nota:** Versões recentes do Selenium já incluem o **Selenium Manager**, que baixa e gerencia o driver do navegador automaticamente, dispensando configurações manuais de `chromedriver` ou `geckodriver`.

---

### 2. Estrutura do Teste E2E

O ciclo de vida de um teste E2E segue quatro etapas principais:

1. **Inicialização do WebDriver:** Abertura da instância do navegador.
2. **Navegação e Espera Explícita (`WebDriverWait`):** Acesso à URL e aguardo pelo carregamento dos elementos sem o uso de `time.sleep()`.
3. **Simulação de Ações:** Preenchimento de campos, cliques e navegação simulando a jornada real do usuário.
4. **Asserções e Encerramento:** Validação do resultado esperado e fechamento seguro do navegador (`driver.quit()`).

---

## ▶️ Executando os Testes

Com o ambiente virtual ativado, execute o comando abaixo na raiz do projeto:

```bash
pytest -v
```