import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

data: pd.DataFrame = pd.read_csv("Linux_2k.log_structured.csv")

qtdOcourranceTime: pd.DataFrame = (
    data["Time"].value_counts().sort_values(ascending=False)
)

monthOcourrance: pd.DataFrame = (
    data["Month"].value_counts().sort_values(ascending=False)
)

qtdOcourranceComponentAndContent: pd.DataFrame = (
    data.groupby("Component")["Content"].value_counts().sort_values(ascending=False)
)

qtdOcourranceTimeAndComponentAndContent: pd.DataFrame = (
    data.groupby(["Time", "Component"])["Content"]
    .value_counts()
    .sort_values(ascending=False)
)

qtdOcourranceMonthAndComponentAndContent: pd.DataFrame = (
    data.groupby(["Component", "Content"])["Month"]
    .value_counts()
    .sort_values(ascending=False)
)

qtdOcourranceDateAndComponentAndContent: pd.DataFrame = (
    data.groupby(["Component", "Content"])["Date"]
    .value_counts()
    .sort_values(ascending=False)
)

st.title("ANÁLISE DE LOGS: André Casimiro da Silva")
st.subheader("DATASET:")
st.link_button(
    "Clique aqui para baixar o dataset",
    " https://github.com/logpai/loghub/tree/master/Linux",
)
st.subheader("TEMA:")
st.write("Logs de mensagem em um servidor Linux")

titleTabs: list[str] = ["CARACTERIZAÇÃO", "ANÁLISE ESTATÍSTICA", "ANÁLISE DE PADRÕES"]
tabs = st.tabs(titleTabs)

with tabs[0]:
    st.subheader("Tipo de sistema:")
    st.write("Linux")
    st.subheader("Estrutura do log:")
    st.dataframe(["Month", "Date", "Time", "Level", "Component", "PID", "Content"])
    st.subheader("Volume de dados (número de linhas, tamanho):")
    st.write("2.000 linhas e 2.25MiB de tamanho")
    st.subheader("Período de tempo coberto:")
    st.write("14 de junho à 27 de julho")
    st.subheader("Principais tipos de eventos encontrados:")
    data_tt = qtdOcourranceComponentAndContent.head(5).index
    st.dataframe(data_tt)

with tabs[1]:
    st.subheader("Total de eventos: " + str(len(data["Content"].unique())))
    st.subheader("Frequência por tipo de evento")
    st.dataframe(qtdOcourranceComponentAndContent)
    st.subheader("Eventos mais frequentes")
    col1MostEvent, col2MostEvent = st.columns(2)
    btnMostEventDF, btnMostEventFigure = False, False

    figEventMostFreq, ax_figEventMostFreq = plt.subplots()
    ax_figEventMostFreq.pie(
        qtdOcourranceComponentAndContent.head(10).values,
        labels=qtdOcourranceComponentAndContent.head(10).index,
        autopct="%1.1f%%",
    )
    ax_figEventMostFreq.set_title("Distribuição dos 10 Componentes mais frequentes")

    with col1MostEvent:
        btnMostEventDF = st.button(
            "Tabela dos 10 Componentes mais frequentes", type="primary"
        )
    with col2MostEvent:
        btnMostEventFigure = st.button(
            "Gráfico dos 10 Componentes mais frequentes", type="primary"
        )
    if btnMostEventDF:
        st.dataframe(qtdOcourranceComponentAndContent.head(10))
    if btnMostEventFigure:
        st.pyplot(figEventMostFreq)

    st.subheader("Eventos mais raros")
    st.dataframe(qtdOcourranceComponentAndContent.tail(10))
    st.subheader("Horários com maior volume de ocorrências")
    col1, col2, col3 = st.columns(3)
    btn1, btn2, btn3 = False, False, False
    with col1:
        btn1 = st.button("Hora", type="primary")
    with col2:
        btn2 = st.button("Dia", type="primary")
    with col3:
        btn3 = st.button("Mês", type="primary")
    if btn1:
        st.dataframe(qtdOcourranceTimeAndComponentAndContent)
    elif btn2:
        st.dataframe(qtdOcourranceDateAndComponentAndContent)
    elif btn3:
        st.dataframe(qtdOcourranceMonthAndComponentAndContent)

    st.subheader("Quantidade de ocorrências por mês")
    col1Month, col2Month = st.columns(2)
    plt.figure(figsize=(3, 3))
    plt.pie(
        monthOcourrance.values,
        labels=monthOcourrance.index,
        autopct="%1.1f%%",
    )
    with col1Month:
        st.pyplot(plt.gcf(), width=400)
    with col2Month:
        st.dataframe(monthOcourrance)
        st.write("Total: " + str(monthOcourrance.sum()))

with tabs[2]:
    st.subheader("Existe padrão de repetição?")
    st.write(
        """
            Sim, os padrões encontrados são referentes a eventos de autênticação, 
            onde o evento mais recorrente se dá sobre a falha de autênticação 
            para um usuário desconhecido, mostrando que algo na requisição 
            não foi enviado corretamente ou não foi reconhecido pelo servidor.
        """
    )
    st.subheader("Existem picos anormais?")
    st.write(
        """
            Sim, no dia 10 de julho ocorreu 80 registros de falha de autênticação para um usuário específico,
            mostrando que algum usuário estava tentando acessar o sistema sem possuir as credênciais de algum usuários,
            podendo ser um indicio de que alguma credêncial de algum usuário desse servidor tenha sido encontrada por alguém malicioso
        """
    )
    st.subheader("Existe concentração de eventos em horários específicos?")
    st.write(
        """
            Sim, os horários abaixo apresentam 23 ocorrências em dias distintos.                 
        """
    )
    st.table(
        [
            "10:05:25",
            "12:52:44",
            "02:38:22",
            "23:16:09",
            "06:39:18",
            "09:27:24",
            "11:35:59",
            "07:57:30",
            "13:17:22",
            "03:55:15",
        ]
    )
    st.subheader("Existem erros recorrentes?")
    st.write(
        """
            Sim, o maior erro que é demonstrado no log é o erro: logrotate - ALERT exited abnormally with [1],
            mostrando um erro que não possui uma descrição clara de causa, sendo relacionada ao processo dos logs.
        """
    )
    st.subheader("É possível tirar alguma conclusão após sua análise?")
    st.write(
        """
            Sim, os logs, por mais que demonstrem padrões e eventos de autênticação, mostram eventos de testes,
            erros de autênticação com outros serviços, como o keberos, possíveis ataques e exclusão de arquivos e diretórios,
            assim sendo capaz de visualizar a amplitude de situaçṍes reais em um servidor, mostrando que
            é necessário realizar um controle de chamadas ao servidor, para a realização de autênticação de um usuário, 
            e realizar a garantia da segurança de comunicação quando ocorrer da falha da utilização do serviço keberos.
        """
    )

st.divider()

st.subheader(
    """
    Para a realização desta análise, foram utilizadas técnicas de processamento de dados, usando a biblioteca pandas, juntamente com uma análise sobre a possibilidade da correlação de colunas do dataset de logs.
    """
)
