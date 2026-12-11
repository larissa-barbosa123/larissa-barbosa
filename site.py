import streamlit as st
from pathlib import Path

# ---------------------------------------------------------
# CONFIGURAÇÕES E INFORMAÇÕES PESSOAIS
# Edite estes dados para deixar o portfólio com a sua cara.
# ---------------------------------------------------------
NOME = "Seu nome"
CURSO = "Técnico em Informática"
INSTITUICAO = "Nome da sua instituição"
ANO_CURSO = "3º ano"
DISCIPLINAS = ["Programação", "Redes de Computadores", "Segurança da Informação"]
HABILIDADES = [
    "Lógica de programação e desenvolvimento de códigos",
    "Conhecimentos básicos de hardware e manutenção",
    "Noções de redes de computadores e segurança digital",
]
HOBBIES = ["Ouvir música", "Desenhar e criar artes", "Conhecer novas tecnologias"]
AREA_INTERESSE = (
    "Ainda estou conhecendo as diferentes possibilidades da Informática. "
    "Tenho interesse em aprender mais sobre desenvolvimento de sistemas e criação "
    "de soluções digitais, mas também quero descobrir qual área combina mais comigo."
)

# Configuração inicial da página
st.set_page_config(
    page_title=f"Portfólio | {NOME}",
    page_icon="💻",
    layout="wide",
)

# Estilo visual simples, com cores escuras e detalhes em lilás
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #10101c 0%, #19152b 55%, #211936 100%);
        color: #f5f1ff;
    }
    h1, h2, h3 { color: #d8bfff !important; }
    p, li, label { color: #eee8fa; }
    .hero {
        padding: 2rem;
        border: 1px solid #594477;
        border-radius: 20px;
        background: rgba(47, 35, 69, 0.72);
        margin-bottom: 1rem;
    }
    .tag {
        display: inline-block;
        padding: 6px 12px;
        margin: 4px 5px 4px 0;
        border-radius: 20px;
        background: #3a2b55;
        color: #eadcff;
        border: 1px solid #8064a8;
        font-size: 0.9rem;
    }
    div[data-testid="stMetric"] {
        background: #2b2140;
        padding: 14px;
        border-radius: 12px;
        border: 1px solid #594477;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Cabeçalho e apresentação inicial
st.markdown(
    f"""
    <div class="hero">
        <h1>💻 Meu Portfólio Digital</h1>
        <h3>Bem-vindo(a) ao meu espaço!</h3>
        <p>Olá! Eu sou <strong>{NOME}</strong>, estudante do curso Técnico em Informática.
        Este portfólio reúne um pouco sobre mim, minha formação, meus interesses
        e alguns recursos interativos.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Imagem local relacionada à tecnologia
imagem = Path(__file__).parent / "imagens" / "tecnologia.svg"
col_texto, col_imagem = st.columns([1.5, 1], vertical_alignment="center")

with col_texto:
    st.header("Sobre mim")
    st.write(
        f"""
        Meu nome é **{NOME}** e sou estudante do curso Técnico em Informática.

        Durante o curso, tenho aprendido sobre diferentes áreas da tecnologia e
        como elas podem ser usadas para resolver problemas do dia a dia.

        Gosto de conhecer ferramentas novas e de desenvolver atividades que
        envolvam criatividade e tecnologia.

        Ainda estou descobrindo quais áreas da Informática mais combinam comigo,
        por isso considero importante aproveitar as oportunidades de aprendizado.

        Este site é uma forma de apresentar um pouco da minha trajetória,
        das coisas que gosto e do que venho aprendendo.
        """
    )

with col_imagem:
    if imagem.exists():
        st.image(str(imagem), use_container_width=True)
    else:
        st.info("Adicione a imagem tecnologia.svg à pasta imagens.")

st.divider()

# Formação acadêmica
st.header("🎓 Minha formação")
c1, c2, c3 = st.columns(3)
c1.metric("Curso", CURSO)
c2.metric("Instituição", INSTITUICAO)
c3.metric("Etapa", ANO_CURSO)

st.subheader("Disciplinas de que mais gosto")
for disciplina in DISCIPLINAS:
    st.markdown(f"- {disciplina}")

st.divider()

# Habilidades, hobbies e área de interesse
st.header("✨ Minhas habilidades")
for habilidade in HABILIDADES:
    st.markdown(f'<span class="tag">{habilidade}</span>', unsafe_allow_html=True)

col_hobbies, col_area = st.columns(2)
with col_hobbies:
    st.subheader("Meus hobbies e atividades favoritas")
    for hobby in HOBBIES:
        st.markdown(f"- {hobby}")

with col_area:
    st.subheader("Área da Informática que gostaria de conhecer")
    st.write(AREA_INTERESSE)

st.divider()

# Formulário interativo do visitante
st.header("📝 Conheça o visitante")
st.write("Preencha os campos abaixo para se apresentar.")

with st.form("formulario_visitante"):
    nome_visitante = st.text_input("Nome do visitante")
    idade_visitante = st.number_input(
        "Idade",
        min_value=0,
        max_value=120,
        value=18,
        step=1,
    )
    curso_visitante = st.selectbox(
        "Curso de interesse",
        [
            "Técnico em Informática",
            "Desenvolvimento de Sistemas",
            "Redes de Computadores",
            "Segurança da Informação",
            "Ainda não decidi",
        ],
    )
    mensagem_visitante = st.text_area("Deixe uma mensagem")
    enviar_formulario = st.form_submit_button("Exibir informações")

# O resultado só aparece depois que o visitante envia o formulário.
if enviar_formulario:
    if nome_visitante.strip():
        st.success("Informações do visitante")
        st.write(f"**Nome:** {nome_visitante}")
        st.write(f"**Idade:** {idade_visitante} anos")
        st.write(f"**Curso selecionado:** {curso_visitante}")
        st.write(f"**Mensagem:** {mensagem_visitante or 'Nenhuma mensagem foi informada.'}")

        # Verifica a idade usando uma estrutura condicional if/else.
        if idade_visitante >= 18:
            st.info("O visitante é maior de idade.")
        else:
            st.info("O visitante é menor de idade.")
    else:
        st.warning("Por favor, informe seu nome antes de continuar.")

st.divider()

# Calculadora com as quatro operações básicas
st.header("🧮 Calculadora")
st.write("Use a calculadora para realizar uma operação matemática.")

col_num1, col_operacao, col_num2 = st.columns([1, 1, 1])
with col_num1:
    numero1 = st.number_input("Primeiro número", value=0.0, key="numero1")
with col_operacao:
    operacao = st.selectbox(
        "Operação",
        ["Adição (+)", "Subtração (-)", "Multiplicação (×)", "Divisão (÷)"],
    )
with col_num2:
    numero2 = st.number_input("Segundo número", value=0.0, key="numero2")

if st.button("Calcular", type="primary"):
    if operacao == "Adição (+)":
        resultado = numero1 + numero2
        st.success(f"Resultado: {numero1:g} + {numero2:g} = {resultado:g}")
    elif operacao == "Subtração (-)":
        resultado = numero1 - numero2
        st.success(f"Resultado: {numero1:g} - {numero2:g} = {resultado:g}")
    elif operacao == "Multiplicação (×)":
        resultado = numero1 * numero2
        st.success(f"Resultado: {numero1:g} × {numero2:g} = {resultado:g}")
    else:
        # Antes de dividir, o programa verifica se o divisor é zero.
        if numero2 == 0:
            st.error("Não é possível dividir por zero. Digite outro segundo número.")
        else:
            resultado = numero1 / numero2
            st.success(f"Resultado: {numero1:g} ÷ {numero2:g} = {resultado:g}")

st.divider()
st.caption(f"Portfólio pessoal de {NOME} • Desenvolvido com Python e Streamlit")
