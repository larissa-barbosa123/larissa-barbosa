import streamlit as st

# Título obrigatório da Atividade
st.title("Meu Site Pessoal")
st.write("Oi! Esse aqui é o meu cantinho na internet. Fica à vontade pra explorar e deixar um recado no final.")

# Seção Sobre mim
st.header("Sobre mim")
st.write("Me chamo Larissa, faço curso técnico de Informática e tô aprendendo a criar sites com Python.")
st.write("Fora das aulas, não vivo sem meu fone de ouvido, uma boa série e gosto muito da Kuromi.")
st.write("Também tenho uma coleção de ursinhos e tô sempre com vontade de ter mais um!")

# Imagem principal
st.header("Minha foto")
st.image("kuromi.jfif", width=250)

# Seção obrigatória: Meus Hobbies (3 atividades)
st.header("Meus Hobbies")
st.write("- Ouvir música no volume máximo (ouço todos os tipos de músicas, sou bem eclética)")
st.write("- Maratonar Outer Banks e ficar teorizando sobre a próxima temporada")
st.write("- Aumentar minha coleção de ursinhos e assistir séries feitas por IA akkkakaak")

# Seção com suas outras fotos
st.header("O que eu mais curto")

st.write("Minha série favorita do momento:")
st.image("outer banks.jfif", width=250)

st.write("Duas músicas que não saem da minha playlist:")
st.image("Tempo Perdido - Legião Urbana.jfif", width=250)
st.image("sujeito de sorte.jfif", width=250)

# Área interativa com nome e idade
st.header("Quem tá visitando?")
nome = st.text_input("Qual é o seu nome?")
if nome:
    st.write("E aí,", nome, "! Valeu pela visita.")

idade = st.number_input("Quantos anos você tem?", min_value=0, max_value=120)
if st.button("Verificar idade"):
    if idade >= 18:
        st.success("Você já é maior de idade!")
    else:
        st.warning("Você ainda é menor de idade!")

# Mural de Recados Secreto
st.header("Mural de Recados")
mensagem = st.text_area("Manda um oi, indica uma música boa ou deixa um recado secreto aí:")

if st.button("Enviar recado"):
    if mensagem:
        st.success("Recado salvo no mural! Valeu por mandar.")
        st.write("O que você escreveu:", mensagem)
    else:
        st.warning("Ei, escreve alguma coisa antes de clicar em enviar!")