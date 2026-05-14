import streamlit as st
import cv2
import numpy as np
from PIL import Image
import time
from io import BytesIO

st.set_page_config(page_title="Pekalongan Web Booth", layout="centered")

st.title("📸 Pekalongan Web Booth")
st.subheader("Ambil 4 foto dan download strip fotomu!")

# Inisialisasi session state untuk menyimpan foto
if 'photos' not in st.session_state:
    st.session_state.photos = []

# Gunakan kamera dari browser
img_file = st.camera_input("Ambil Foto")

if img_file:
    # Simpan foto ke dalam daftar jika belum mencapai 4
    if len(st.session_state.photos) < 4:
        img = Image.open(img_file)
        st.session_state.photos.append(img)
        st.success(f"Foto {len(st.session_state.photos)} berhasil diambil!")
    else:
        st.warning("Sudah ada 4 foto. Reset untuk mulai baru.")

# Tombol Reset
if st.button("Reset Sesi"):
    st.session_state.photos = []
    st.rerun()

# Jika sudah ada 4 foto, buat photostrip
if len(st.session_state.photos) == 4:
    st.divider()
    st.info("Sedang menyusun photostrip...")
    
    # Ukuran tiap foto
    w, h = 600, 400
    p = 20
    strip_w = w + (p * 2)
    strip_h = (h * 4) + (p * 5)
    
    strip = Image.new("RGB", (strip_w, strip_h), "white")
    
    for i, img in enumerate(st.session_state.photos):
        img_resized = img.resize((w, h))
        strip.paste(img_resized, (p, p + (i * (h + p))))
    
    # Tampilkan hasil
    st.image(strip, caption="Hasil Photostrip Anda", use_container_width=True)
    
    # Siapkan file untuk didownload
    buf = BytesIO()
    strip.save(buf, format="PNG")
    byte_im = buf.getvalue()
    
    st.download_button(
        label="📥 Download Hasil Foto",
        data=byte_im,
        file_name="pekalongan_strip.png",
        mime="image/png"
    )
    