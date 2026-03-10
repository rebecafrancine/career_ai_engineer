import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Career AI for Data Engineers",
    page_icon="🤖",
    layout="wide"
)

st.title("Career AI Agents para Engenheiros de Dados")

st.markdown("""
Esta aplicação utiliza múltiplos agentes de IA para apoiar evolução de carreira em engenharia de dados.
""")

menu = st.sidebar.selectbox(
    "Escolha um agente",
    [
        "📊 Avaliação de Habilidades",
        "🧭 Estratégia de Carreira",
        "📚 Planejador de Estudos",
        "💡 Gerador de Projetos",
        "🧩 Decomposição de Projeto",
        "🏗 Revisão de Arquitetura",
        "🚀 Plano de Desenvolvimento Individual"
    ]
)

# -----------------------------
# Skill Assessment
# -----------------------------

if menu == "📊 Avaliação de Habilidades":

    st.header("Avaliação de Habilidades")

    st.write(
        """
        Este agente analisa seu perfil profissional e identifica:

        - nível técnico
        - principais pontos fortes
        - lacunas de conhecimento
        - recomendações de evolução
        """
    )

    with st.expander("Ver exemplo de input"):

        st.code(
        """
        Sou engenheira de dados pleno.

        Stack:
        Python - médio
        SQL - médio
        Airflow - básico
        BigQuery - médio
        dbt - médio
        Kubernetes - básico

        Tenho experiência com pipelines batch e modelagem de dados.
        Quero evoluir para engenheira de dados sênior.
        """
        )

    profile = st.text_area("Descreva seu perfil profissional")

    if st.button("Analisar habilidades"):

        with st.spinner("Analisando perfil..."):

            response = requests.post(
                f"{API_URL}/skill-assessment",
                json={"profile": profile}
            ).json()

        st.success("Análise concluída")
        st.write(response["result"])


# -----------------------------
# Career Strategy
# -----------------------------

elif menu == "🧭 Estratégia de Carreira":

    st.header("Estratégia de Carreira")

    st.write(
        """
        Cria um roadmap profissional baseado no seu perfil atual.
        """
    )

    with st.expander("Ver exemplo de input"):

        st.code(
        """
        Sou engenheira de dados pleno.

        Stack:
        Python - médio
        SQL - médio
        Airflow - básico
        BigQuery - médio
        dbt - médio
        Kubernetes - básico

        Tenho experiência com pipelines batch e modelagem de dados.
        Quero evoluir para engenheira de dados sênior.
        """
        )

    profile = st.text_area("Descreva seu perfil profissional")

    if st.button("Gerar estratégia de carreira"):

        with st.spinner("Gerando estratégia..."):

            response = requests.post(
                f"{API_URL}/career-strategy",
                json={"profile": profile}
            ).json()

        st.success("Estratégia criada")
        st.write(response["result"])


# -----------------------------
# Study Planner
# -----------------------------

elif menu == "📚 Planejador de Estudos":

    st.header("Planejador de Estudos")

    st.write(
        """
        Cria um plano estruturado de aprendizado baseado no seu objetivo.
        """
    )

    with st.expander("Ver exemplo de input"):

        st.code(
        """
        Sou engenheira de dados.

        Stack:
        Python
        Airflow
        BigQuery

        Quero aprender arquitetura de dados e streaming.
        """
        )

    profile = st.text_area("Descreva seu objetivo de aprendizado")

    if st.button("Gerar plano de estudos"):

        with st.spinner("Criando plano de estudos..."):

            response = requests.post(
                f"{API_URL}/study-plan",
                json={"profile": profile}
            ).json()

        st.success("Plano criado")
        st.write(response["result"])


# -----------------------------
# Project Generator
# -----------------------------

elif menu == "💡 Gerador de Projetos":

    st.header("Gerador de Projetos")

    st.write(
        """
        Sugere projetos práticos para desenvolver habilidades e criar portfólio.
        """
    )

    with st.expander("Ver exemplo de input"):

        st.code(
        """
        Sou engenheira de dados pleno.

        Stack:
        Python - médio
        SQL - médio
        Airflow - básico
        BigQuery - médio
        dbt - médio
        Kubernetes - básico

        Tenho experiência com pipelines batch e modelagem de dados.
        Quero evoluir para engenheira de dados sênior.
        """
        )

    profile = st.text_area("Descreva sua stack ou objetivo")

    if st.button("Gerar projetos"):

        with st.spinner("Gerando ideias de projetos..."):

            response = requests.post(
                f"{API_URL}/project-generator",
                json={"profile": profile}
            ).json()

        st.success("Projetos gerados")
        st.write(response["result"])


# -----------------------------
# Project Decomposer
# -----------------------------

elif menu == "🧩 Decomposição de Projeto":

    st.header("Decomposição de Projeto")

    st.write(
        """
        Divide um projeto grande em tarefas técnicas organizadas.
        """
    )

    with st.expander("Ver exemplo de input"):

        st.code(
        """
        Projeto: Pipeline de dados de e-commerce.

        Eventos chegam via PubSub.
        Processamento com Dataflow.
        Armazenamento em BigQuery.
        Modelagem com dbt.
        """
        )

    project = st.text_area("Descreva o projeto")

    if st.button("Decompor projeto"):

        with st.spinner("Decompondo projeto..."):

            response = requests.post(
                f"{API_URL}/project-decomposer",
                json={"project": project}
            ).json()

        st.success("Projeto estruturado")
        st.write(response["result"])


# -----------------------------
# Architecture Review
# -----------------------------

elif menu == "🏗 Revisão de Arquitetura":

    st.header("Revisão de Arquitetura de Dados")

    st.write(
        """
        Analisa uma arquitetura de dados e sugere melhorias.
        """
    )

    with st.expander("Ver exemplo de input"):

        st.code(
        """
        Eventos enviados para PubSub.

        Processamento com Dataflow.

        Dados armazenados no BigQuery.

        Transformações com dbt.
        """
        )

    architecture = st.text_area("Descreva a arquitetura")

    if st.button("Revisar arquitetura"):

        with st.spinner("Analisando arquitetura..."):

            response = requests.post(
                f"{API_URL}/architecture-review",
                json={"architecture": architecture}
            ).json()

        st.success("Revisão concluída")
        st.write(response["result"])

if menu == "🚀 Plano de Desenvolvimento Individual":
    st.header("Plano de Desenvolvimento Individual")
    st.write(
        """
        Analisa um feedback e sugere um plano de desenvolvimento individual
        """
    )

    with st.expander("Ver exemplo de input"):

        st.code(
        """
        A colaboradora tem um bom entendimento de Python, 
        mas precisa aprender mais sobre SQL para trabalhar com bancos de dados.
        Precisa se comunicar melhor nas reuniões.
        """
        )

    feedback = st.text_area("Descreva o feedback")

    if st.button("Gerar plano"):

        with st.spinner("Analisando feedback..."):

            response = requests.post(
                f"{API_URL}/individual-plan",
                json={"feedback": feedback}
            ).json()

        st.success("Plano concluído")
        st.write(response["result"])