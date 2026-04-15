import streamlit as st
import moviepy.editor as mp
import os

# --- KONFIGURACE ---
st.set_page_config(page_title="AI Video Text Agent", layout="wide")

st.title("🎬 AI Video Text & Translation Agent")
st.write("Nahrajte video bez textu a zadejte nové texty. Aplikace vygeneruje verze pro každý řádek.")

# --- SIDEBAR: NASTAVENÍ ---
st.sidebar.header("Nastavení textu")
font_size = st.sidebar.slider("Velikost písma", 20, 200, 70)
font_color = st.sidebar.color_picker("Barva písma", "#FFFFFF")
# Cesta k fontu - Rubik-Bold.ttf musí být ve stejné složce
font_path = "Rubik-Bold.ttf" 

# Časování: Kdy má text zmizet (před logem)
end_time = st.sidebar.number_input("Kdy má text zmizet (sekundy)", value=8.0)

# --- HLAVNÍ ROZHRANÍ ---
col1, col2 = st.columns(2)

with col1:
    uploaded_clean = st.file_uploader("1. Nahraj video BEZ textu", type=["mp4", "mov"])
    
with col2:
    texts_input = st.text_area("2. Vložte texty (každý nový řádek = nové video)", 
                               "Tvoje znamenie ísť s kamošmi pod stan\nTwój znak, by iść pod namiot")

if uploaded_clean and st.button("🚀 Spustit hromadnou výrobu"):
    # Uložení dočasného souboru
    with open("temp_clean.mp4", "wb") as f:
        f.write(uploaded_clean.read())
    
    video = mp.VideoFileClip("temp_clean.mp4")
    new_texts = [t.strip() for t in texts_input.split('\n') if t.strip()]
    
    st.divider()
    st.subheader("Průběh zpracování:")

    for i, line in enumerate(new_texts):
        st.write(f"Zpracovávám {i+1}/{len(new_texts)}: '{line}'")
        
        # Vytvoření textové vrstvy
        txt_clip = (mp.TextClip(line, 
                                fontsize=font_size, 
                                color=font_color, 
                                font=font_path,
                                method='label',
                                size=(video.w * 0.8, None))
                    .set_start(0)
                    .set_duration(end_time)
                    .set_position(('center', 'center')))

        # Složení a export
        final_video = mp.CompositeVideoClip([video, txt_clip])
        output_filename = f"video_verze_{i+1}.mp4"
        final_video.write_videofile(output_filename, codec="libx264", audio=True)
        
        # Tlačítko pro stažení
        with open(output_filename, "rb") as file:
            st.download_button(label=f"📥 Stáhnout: {line}", 
                               data=file, 
                               file_name=output_filename, 
                               mime="video/mp4")
        
        st.success(f"Video '{line}' je hotovo!")

st.info("Tip: Ujistěte se, že soubor 'Rubik-Bold.ttf' je ve stejné složce jako tento skript.")