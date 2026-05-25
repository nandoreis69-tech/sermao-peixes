import streamlit as st
import random

# Configuração da página
st.set_page_config(
    page_title="Simulador Barroco: O Sermão dos Peixes",
    page_icon="🐟",
    layout="wide"
)

# Inicializar o histórico de chat na memória do Streamlit se não existir
if "chat_vieira" not in st.session_state:
    st.session_state.chat_vieira = [{"role": "assistant", "content": "Louvado seja Deus, meu caro leitor. Sou o Padre António Vieira. Que passagem do meu Sermão aos Peixes te traz dúvidas no dia de hoje? Pergunta-me sobre a hipocrisia do Polvo ou a vaidade do Voador!"}]

if "chat_peixe" not in st.session_state:
    st.session_state.chat_peixe = [{"role": "assistant", "content": "Podes olhar para mim e ver apenas um Polvo... mas eu sei bem como me camuflar. Estás aqui para me julgar em nome do Pregador?"}]

st.title("🐟 Simulador Barroco: Retórica no Aquário")
st.caption("Aplicação Autónoma para Exploração do Sermão de Santo António aos Peixes (11.º Ano)")

# Criação de Abas na Interface
aba1, aba2, aba3 = st.tabs(["📖 Guia de Estudo", "✍️ Conversa com Vieira (Tutor)", "🐙 O Tribunal do Mar (Desafio)"])

# ABA 1: CONTEÚDO DA OBRA
with aba1:
    st.header("A Alegoria dos Peixes")
    st.write("Explora as características que Padre António Vieira atribui a cada uma das suas 'audiências' no Maranhão:")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🌟 Os Louvores (As Virtudes)")
        st.markdown("""
        *   **Peixe de Tobias:** Tem o poder de curar a cegueira e o coração. Representa a virtude da cura e da salvação espiritual.
        *   **Remora:** Sendo tão pequena, consegue travar o andamento de um grande navio. Representa a força da palavra e do freio moral contra o pecado.
        """)
    with col2:
        st.subheader("🌊 Les Repreensões (Os Vícios)")
        st.markdown("""
        *   **O Roncador:** Pequeno, mas faz muito barulho. Representa a soberba, a vaidade e os homens que muito falam mas pouco valem.
        *   **O Pegador:** Vive agarrado aos peixes grandes, dependendo deles. Representa o oportunismo, o parasitismo e os que vivem à custa do poder dos outros.
        *   **O Voador:** Quer erguer-se acima do mar e acaba caçado pelas aves. Representa a ambição desmedida que leva à queda.
        *   **O Polvo:** Disfarça-se, muda de cor e parece um monge com os seus tentáculos. É o maior traidor, representando a hipocrisia e a traição.
        """)

# ABA 2: CHAT COM O PADRE ANTÓNIO VIEIRA (TUTOR IA)
with aba2:
    st.header("💬 Consulta o Pregador")
    st.write("Usa este espaço para pedir ao Padre António Vieira que te explique aspetos do sermão ou figuras de estilo barrocas.")
    
    # Mostrar mensagens anteriores
    for msg in st.session_state.chat_vieira:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            
    # Input do Aluno
    if prompt_vieira := st.chat_input("Pergunta ao Padre António Vieira (ex: O que representa o Polvo?):", key="input_v"):
        with st.chat_message("user"):
            st.write(prompt_vieira)
        st.session_state.chat_vieira.append({"role": "user", "content": prompt_vieira})
        
        # Simulação de Respostas (Lógica de Tutor)
        resposta = "Interessante questão sobre a minha arte de pregar. "
        p_lower = prompt_vieira.lower()
        if "polvo" in p_lower:
            resposta = "Ah, o Polvo! É o maior traidor da natureza. Com a sua aparência de monge e a sua camuflagem de cores, ele engana as suas presas. Usei-o para criticar a hipocrisia dos homens brancos no Maranhão que fingem ser santos mas destroem o próximo."
        elif "voador" in p_lower:
            resposta = "O Voador simboliza a ambição. Sendo peixe, quis ser ave e voar alto. O resultado? Acabou pescado no ar ou comido no mar. É o castigo daqueles que não se contentam com o seu estado e procuram a soberba."
        elif "estilo" in p_lower or "figura" in p_lower:
            resposta = "O estilo barroco vive do contraste! Abuso da antítese (como a luz e a sombra, o céu e a terra) e da gradação para impressionar o intelecto e mover a alma dos pecadores."
        else:
            resposta = f"Como escrevi no meu Exórdio: as vossas dúvidas mostram que quereis aprender. Sobre '{prompt_vieira}', lembra-te sempre de que a palavra de Deus é como a semente: tem de cair em terra boa para dar fruto. Foca-te na crítica que faço à exploração dos índios."
            
        with st.chat_message("assistant"):
            st.write(resposta)
        st.session_state.chat_vieira.append({"role": "assistant", "content": resposta})

# ABA 3: DESAFIO - ENCONTRAR O PEIXE (ROLEPLAY)
with aba3:
    st.header("🐙 O Tribunal do Mar: Confronta o Polvo")
    st.write("Imagina que és um auditor da Coroa ou o próprio Vieira. Tens de fazer o Polvo admitir o seu crime de hipocrisia.")
    
    for msg in st.session_state.chat_peixe:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            
    if prompt_peixe := st.chat_input("O que dizes ao Polvo para o desmascarar?", key="input_p"):
        with st.chat_message("user"):
            st.write(prompt_peixe)
        st.session_state.chat_peixe.append({"role": "user", "content": prompt_peixe})
        
        # Respostas reativas do Polvo
        p_lower = prompt_peixe.lower()
        if "traidor" in p_lower or "enganas" in p_lower:
            resp_peixe = "Eu traidor? Apenas mudo de cor para sobreviver neste mar cruel! Não fazem os homens o mesmo nos seus palácios e igrejas, mudando de opinião conforme o vento?"
        elif "monge" in p_lower or "braços" in p_lower:
            resp_peixe = "Os meus tentáculos parecem as mangas de um monge, admito. Mas eu não finjo rezar, apenas abraço quem se aproxima... de forma um pouco mais apertada, confesso."
        else:
            resp_peixe = "As tuas palavras são complexas como a retórica de Vieira. Mas enquanto tu falas, eu continuo aqui, invisível, misturado na areia do fundo do mar. Consegues mesmo provar a minha culpa?"
            
        with st.chat_message("assistant"):
            st.write(resp_peixe)
        st.session_state.chat_peixe.append({"role": "assistant", "content": resp_peixe})