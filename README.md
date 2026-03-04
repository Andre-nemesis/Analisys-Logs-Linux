# Análise de Logs Linux com Streamlit

Aplicação web desenvolvida com **Python** utilizando as bibliotecas **Pandas**, **Matplotlib** e **Streamlit** para análise exploratória de logs de um servidor Linux.

O projeto realiza a leitura de um dataset estruturado de logs e apresenta análises estatísticas e identificação de padrões por meio de tabelas e gráficos interativos.

---

## Tecnologias Utilizadas

* **Python 3**
* **Pandas** – Processamento e análise de dados
* **Matplotlib** – Visualização gráfica
* **Streamlit** – Criação da interface web interativa

---

## Dataset

* **Origem:** Repositório LogHub (Linux Logs)
* **Link:** [https://github.com/logpai/loghub/tree/master/Linux](https://github.com/logpai/loghub/tree/master/Linux)
* **Arquivo utilizado:** `Linux_2k.log_structured.csv`
* **Volume de dados:**

  * 2.000 linhas
  * 2.25 MiB
* **Período coberto:** 14 de junho a 27 de julho

### Conclusões

A análise demonstra que:

* Existem padrões claros de falhas de autenticação.
* Há indícios de possíveis tentativas de acesso indevido.
* O servidor apresenta eventos reais variados:

  * Testes
  * Falhas de autenticação (incluindo Kerberos)
  * Exclusão de arquivos
  * Processos internos do sistema

Isso evidencia a necessidade de:

* Controle rigoroso de tentativas de login
* Monitoramento de padrões anormais
* Reforço na segurança de comunicação
* Auditoria contínua de logs

---

## 🛠 Como Executar o Projeto

### 1️⃣ Instalar dependências

```bash
pip install streamlit pandas matplotlib
```

### 2️⃣ Executar a aplicação

```bash
streamlit run nome_do_arquivo.py
```

Substitua `metrics.py` pelo nome do seu script.

---

## Metodologia

A análise foi realizada utilizando:

* Processamento e agregação de dados com **Pandas**
* Agrupamentos (`groupby`)
* Contagem de ocorrências (`value_counts`)
* Ordenação estatística
* Visualizações com **Matplotlib**
* Interface interativa com **Streamlit**

---

## Autor

**André Casimiro da Silva**

---
