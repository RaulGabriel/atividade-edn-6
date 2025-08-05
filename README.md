# Atividade Prática 06: Python, Módulos e APIs

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Requests](https://img.shields.io/badge/Requests-API-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

Projeto desenvolvido para o curso da **Escola da Nuvem**, com foco na utilização de módulos nativos do Python e na comunicação com APIs externas para obter dados em tempo real.

---

## Sobre o Projeto

Este projeto consiste em uma aplicação de console que oferece um menu com quatro ferramentas poderosas. Cada ferramenta demonstra a capacidade do Python de interagir com a web e realizar tarefas úteis, desde a geração de dados aleatórios até a consulta de informações em serviços online.

---

## Funcionalidades

* **1. Gerador de Senha Aleatória:**
    * Cria senhas seguras e personalizáveis, combinando letras, números e caracteres especiais, utilizando os módulos `random` e `string` do Python.

* **2. Gerador de Perfil de Usuário:**
    * Utiliza a API **[Random User Generator](https://randomuser.me/)** para buscar e exibir um perfil de usuário aleatório, incluindo nome, email e país.

* **3. Consulta de Endereço por CEP:**
    * Integração com a API **[ViaCEP](https://viacep.com.br/)** para buscar e exibir informações de endereço (logradouro, bairro, cidade e estado) a partir de um CEP brasileiro.

* **4. Consulta de Cotação de Moeda:**
    * Comunicação com a **[AwesomeAPI](https://docs.awesomeapi.com.br/api-de-moedas)** para obter a cotação atual de moedas estrangeiras (como Dólar e Euro) em relação ao Real (BRL).

---

## APIs e Fontes Utilizadas

Este projeto consome dados das seguintes APIs públicas:

* **Random User Generator:** Uma API de código aberto para gerar dados de usuários aleatórios. Essencial para testes e prototipação.
    * **Fonte:** [https://randomuser.me/](https://randomuser.me/)
* **ViaCEP:** Webservice gratuito e de alto desempenho para consulta de Códigos de Endereçamento Postal (CEPs) do Brasil.
    * **Fonte:** [https://viacep.com.br/](https://viacep.com.br/)
* **AwesomeAPI:** API de cotações que centraliza diversas fontes de informação, fornecendo dados financeiros e de câmbio de forma simples.
    * **Fonte:** [https://docs.awesomeapi.com.br/api-de-moedas](https://docs.awesomeapi.com.br/api-de-moedas)

---

## Como Executar

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/RaulGabriel/atividade-edn-6.git](https://github.com/RaulGabriel/atividade-edn-6.git)
    ```
2.  **Navegue até a pasta do projeto:**
    ```bash
    cd atividade-edn-6
    ```
3.  **Instale as dependências:**
    ```bash
    pip install requests
    ```
4.  **Execute o arquivo Python:**
    ```bash
    python nome_do_arquivo.py
    ```
    *(Substitua `nome_do_arquivo.py` pelo nome real do seu arquivo)*

---
