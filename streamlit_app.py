import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Metaverso VR - Tinkercad",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 Metaverso con modelo Tinkercad")
st.markdown("**WASD** + mouse para moverte. En gafas VR usa el botón **Enter VR**.")

# Nota importante: para que el modelo cargue en Streamlit
# debes subir tinker.obj y obj.mtl a GitHub Pages primero
# y poner aquí la URL pública de cada uno.

OBJ_URL = "https://TUUSUARIO.github.io/metaverso-vr/tinker.obj"   # ← Cambia esto
MTL_URL = "https://TUUSUARIO.github.io/metaverso-vr/obj.mtl"       # ← Cambia esto

html_code = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <script src="https://aframe.io/releases/1.6.0/aframe.min.js"></script>
  <script src="https://cdn.jsdelivr.net/gh/c-frame/aframe-extras@7.5.0/dist/aframe-extras.min.js"></script>
  <style>
    body {{ margin: 0; overflow: hidden; background: #0f0f23; }}
  </style>
</head>
<body>
  <a-scene 
    background="color: #0f0f23"
    renderer="colorManagement: true; antialias: true"
    vr-mode-ui="enabled: true"
    embedded
    style="width: 100%; height: 100%;">

    <a-assets>
      <a-asset-item id="modelo-obj" src="{OBJ_URL}"></a-asset-item>
      <a-asset-item id="modelo-mtl" src="{MTL_URL}"></a-asset-item>
    </a-assets>

    <a-light type="ambient" color="#505070" intensity="0.6"></a-light>
    <a-light type="directional" color="#ffffff" intensity="1" position="4 10 5"></a-light>

    <a-plane position="0 0 0" rotation="-90 0 0" width="40" height="40" color="#1a1a3e"></a-plane>
    <a-sky color="#0a0a1f"></a-sky>

    <a-text value="Modelo Tinkercad" position="0 3.2 -5" align="center" color="#ffffff" scale="1.6 1.6 1.6"></a-text>

    <!-- Modelo incrustado -->
    <a-entity 
      obj-model="obj: #modelo-obj; mtl: #modelo-mtl"
      position="0 0.1 -6"
      scale="0.08 0.08 0.08"
      rotation="0 180 0">
    </a-entity>

    <a-box position="0 0.05 -6" width="5" height="0.1" depth="4" color="#2a2a5a"></a-box>

    <a-entity id="rig" movement-controls="fly: false; speed: 0.25" position="0 0 3">
      <a-entity camera look-controls position="0 1.6 0"></a-entity>
      <a-entity laser-controls="hand: left"></a-entity>
      <a-entity laser-controls="hand: right"></a-entity>
    </a-entity>

  </a-scene>
</body>
</html>
"""

components.html(html_code, height=700, scrolling=False)

st.info("💡 Primero sube los archivos a GitHub Pages y actualiza las URLs OBJ_URL y MTL_URL en el código.")
