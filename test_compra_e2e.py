import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time 


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    # Desativa a verificação de senhas vazadas diretamente na engine do Chrome
    options.add_argument("--disable-features=PasswordLeakDetection")
    
    # Desativa o gerenciador de senhas e os alertas de senha comprometida nas preferências
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()

def test_jornada_completa_compra(driver):
    wait = WebDriverWait(driver, 10)

    # 1. Acessar a aplicação e realizar login
    driver.get("https://www.saucedemo.com/")
    time.sleep(3)  # Pequena pausa para garantir que a página esteja carregada
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(
        "standard_user"
    )
    time.sleep(3)  # Pequena pausa para garantir que o campo de senha esteja pronto
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    time.sleep(3)  # Pequena pausa para garantir que o botão de login esteja pronto
    driver.find_element(By.ID, "login-button").click()
    time.sleep(3)  # Pequena pausa para garantir que a página inicial esteja carregada
    # 2. Adicionar dois produtos distintos ao carrinho
    wait.until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    ).click()
    time.sleep(3)  # Pequena pausa para garantir que o botão esteja pronto
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
    time.sleep(3)  # Pequena pausa para garantir que o botão esteja pronto

    # 3. Verificar se o ícone do carrinho atualizou para '2'
    badge_carrinho = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )
    assert badge_carrinho.text == "2"

    # 4. Acessar o carrinho, validar os itens e ir para o Checkout
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(3)  # Pequena pausa para garantir que os itens do carrinho estejam carregados
    itens_carrinho = wait.until(
        EC.visibility_of_all_elements_located(
            (By.CLASS_NAME, "inventory_item_name")
        )
    )
    nomes_itens = [item.text for item in itens_carrinho]
    assert "Sauce Labs Backpack" in nomes_itens
    assert "Sauce Labs Bike Light" in nomes_itens

    driver.find_element(By.ID, "checkout").click()
    time.sleep(3)  # Pequena pausa para garantir que a página de checkout esteja carregada
    # 5. Preencher os dados de entrega e continuar
    wait.until(
        EC.visibility_of_element_located((By.ID, "first-name"))
    ).send_keys("Maria")
    time.sleep(3)  # Pequena pausa para garantir que o campo de sobrenome esteja pronto
    driver.find_element(By.ID, "last-name").send_keys("Silva")
    time.sleep(3)  # Pequena pausa para garantir que o campo de sobrenome esteja pronto
    driver.find_element(By.ID, "postal-code").send_keys("57000-000")
    time.sleep(3)  # Pequena pausa para garantir que o campo de sobrenome esteja pronto
    driver.find_element(By.ID, "continue").click()

    # 6. Validar o resumo da compra (valores) e finalizar
    subtotal = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "summary_subtotal_label"))
    ).text
    total = driver.find_element(By.CLASS_NAME, "summary_total_label").text
    time.sleep(3)  # Pequena pausa para garantir que o campo de sobrenome esteja pronto
    assert "Item total: $39.98" in subtotal
    assert "Total: $43.18" in total

    driver.find_element(By.ID, "finish").click()

    # Asserção Final: confirmar a mensagem de sucesso do pedido
    mensagem_sucesso = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
    )
    assert mensagem_sucesso.text == "Thank you for your order!"
    time.sleep(3)  # Pequena pausa para garantir que o campo de sobrenome esteja pronto

def test_login_usuario_bloqueado(driver):
    wait = WebDriverWait(driver, 10)

    # 1. Acessar a página inicial de login
    driver.get("https://www.saucedemo.com/")
    time.sleep(3)  # Pequena pausa para garantir que a página esteja carregada

    # 2. Preencher credenciais do usuário bloqueado e clicar em Login
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(
        "locked_out_user"
    )
    time.sleep(3)  # Pequena pausa para garantir que o campo de senha esteja pronto
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    time.sleep(3)  # Pequena pausa para garantir que o campo de sobrenome esteja pronto
    driver.find_element(By.ID, "login-button").click()
    time.sleep(3)  # Pequena pausa para garantir que a mensagem de erro esteja visível
    # 3. Asserção 1: Confirmar que o usuário permaneceu na página de login
    assert driver.current_url == "https://www.saucedemo.com/"

    # 4. Asserção 2: Validar a exibição e o texto exato da mensagem de bloqueio
    mensagem_erro = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert (
        mensagem_erro.text
        == "Epic sadface: Sorry, this user has been locked out."
    )
    time.sleep(3)  # Pequena pausa para garantir que o campo de sobrenome esteja pronto