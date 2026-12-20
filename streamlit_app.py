import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Metaverso VR",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 Espacio Metaverso VR")
st.markdown("Usa **WASD** + mouse en PC. En gafas VR pulsa el botón **Enter VR**.")

# Código HTML del metaverso
html_code = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <script src="https://aframe.io/releases/1.6.0/aframe.min.js"></script>
  <script src="https://cdn.jsdelivr.net/gh/c-frame/aframe-extras@7.5.0/dist/aframe-extras.min.js"></script>
  <style>
    body { margin: 0; overflow: hidden; background: #0f0f23; }
  </style>
</head>
<body>
  <a-scene 
    background="color: #0f0f23"
    renderer="colorManagement: true; antialias: true"
    vr-mode-ui="enabled: true"
    embedded
    style="width: 100%; height: 100%;">

    <a-light type="ambient" color="#404060" intensity="0.5"></a-light>
    <a-light type="directional" color="#ffffff" intensity="0.9" position="3 8 2"></a-light>

    <a-plane position="0 0 0" rotation="-90 0 0" width="50" height="50" color="#1a1a3e"></a-plane>
    <a-sky color="#0a0a1f"></a-sky>

    <a-text value="Bienvenido al Metaverso" position="0 3.5 -6" align="center" color="#ffffff" scale="2 2 2"></a-text>

    <a-box position="-3 0.5 -7" rotation="0 45 0" color="#4CC3D9"
           animation="property: rotation; to: 0 405 0; loop: true; dur: 10000"></a-box>

    <a-sphere position="0 1.5 -8" radius="1.2" color="#EF2D5E"
              animation="property: position; to: 0 2.8 -8; dir: alternate; loop: true; dur: 2500"></a-sphere>

    <a-cylinder position="3 0.75 -7" radius="0.6" height="1.5" color="#FFC65D"></a-cylinder>

    <a-box position="0 0.1 -5" width="4" height="0.2" depth="4" color="#2a2a5a"></a-box>

    <a-entity id="rig" movement-controls="fly: false; speed: 0.25" position="0 0 2">
      <a-entity camera look-controls position="0 1.6 0"></a-entity>
      <a-entity laser-controls="hand: left"></a-entity>
      <a-entity laser-controls="hand: right"></a-entity>
    </a-entity>

  </a-scene>
</body>
</html>
"""

# Mostrar el metaverso
components.html(html_code, height=700, scrolling=False)

st.markdown("---")
st.info("💡 Tip: Abre esta app en el navegador de tus gafas VR para entrar en modo inmersivo.")
