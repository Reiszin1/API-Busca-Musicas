import requests
import streamlit as st
from typing import Optional

def buscar_letra(banda: str, musica: str) -> Optional[str]:
    """
    Busca a letra de uma música na API lyrics.ovh
    
    Args:
        banda: Nome da banda/artista
        musica: Nome da música
        
    Returns:
        String com a letra da música ou None se não encontrada
    """
    if not banda.strip() or not musica.strip():
        return None
        
    try:
        endpoint = f"https://api.lyrics.ovh/v1/{banda.strip()}/{musica.strip()}"
        response = requests.get(endpoint, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return data.get('lyrics', '')
        else:
            return None
            
    except requests.exceptions.RequestException:
        return None
    except Exception:
        return None


def main():
    """Função principal da aplicação"""
    
    # Interface
    st.image("https://i.gifer.com/Z0dU.gif")
    st.title("🎵 Letras de Músicas")
    st.markdown("---")
    
    # Inputs com validação
    col1, col2 = st.columns(2)
    
    with col1:
        banda = st.text_input(
            "🎤 Nome da banda/artista", 
            placeholder="Ex: Coldplay, Ed Sheeran...",
            key="banda"
        )
    
    with col2:
        musica = st.text_input(
            "🎼 Nome da música", 
            placeholder="Ex: Yellow, Shape of You...",
            key="musica"
        )
    
    # Botão de pesquisa
    pesquisar = st.button("🔍 Buscar Letra", type="primary", use_container_width=True)
    
    # Validação de entrada
    if pesquisar:
        if not banda.strip() or not musica.strip():
            st.warning("⚠️ Por favor, preencha ambos os campos!")
            return
        
        # Estado de carregamento
        with st.spinner("🔍 Buscando letra..."):
            letra = buscar_letra(banda, musica)
        
        # Resultado
        if letra:
            st.success("✅ Letra encontrada com sucesso!")
            st.markdown("---")
            
            # Formatação da letra
            st.markdown("### 📝 Letra da música:")
            st.text_area(
                "Letra", 
                value=letra, 
                height=400, 
                disabled=True,
                key="letra_display"
            )
            
            # Botão para copiar
            st.markdown("---")
            col_copy, col_new = st.columns([1, 1])
            
            with col_copy:
                if st.button("📋 Copiar letra", use_container_width=True):
                    st.code(letra, language=None)
                    
            with col_new:
                if st.button("🆕 Nova busca", use_container_width=True):
                    st.rerun()
                    
        else:
            st.error("❌ Letra não encontrada. Verifique se o nome da banda e música estão corretos.")
            st.info("💡 Dicas: Use nomes em inglês, verifique a grafia e tente variações do nome do artista.")

if __name__ == "__main__":
    main()