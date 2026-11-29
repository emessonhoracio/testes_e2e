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
pip install selenium pytest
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

### 3. Exemplo Completo com `pytest`

Crie um arquivo chamado `test_fluxo_e2e.py` e adicione o código abaixo:

```python
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    # Setup: inicia o navegador
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    # Teardown: encerra o navegador após o teste (mesmo em caso de falha)
    browser.quit()


def test_login_sucesso(driver):
    wait = WebDriverWait(driver, 10)
    
    # 1. Navega até a página inicial
    driver.get("https://exemplo.com/login")

    # 2. Aguarda os elementos e simula a interação do usuário
    campo_usuario = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    campo_usuario.send_keys("admin")
    
    driver.find_element(By.ID, "password").send_keys("123456")
    driver.find_element(By.ID, "btn-login").click()

    # 3. Valida o resultado esperado (Asserções)
    titulo = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h1")))
    assert titulo.text == "Painel Principal"
    assert "/dashboard" in driver.current_url
```

---

## ▶️ Executando os Testes

Com o ambiente virtual ativado, execute o comando abaixo na raiz do projeto:

```bash
pytest -v
```

---

## 💡 Boas Práticas

* **Evite `time.sleep()`:** Utilize sempre `WebDriverWait` com `expected_conditions` para tornar os testes mais rápidos e resilientes.
* **Seletores estáveis:** Dê preferência a atributos `id`, `name` ou atributos dedicados a testes (como `data-testid`) em vez de XPaths longos e frágeis.
* **Page Object Model (POM):** Conforme a suíte de testes crescer, separe o mapeamento dos elementos das páginas da lógica de validação dos testes.