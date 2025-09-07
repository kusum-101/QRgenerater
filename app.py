import streamlit as st
import pyqrcode
import png
from io import BytesIO

# 🎨 Page config
st.set_page_config(page_title="QR Code Generator", page_icon="🔗", layout="centered")

# 🌟 Title
st.markdown(
    "<h2 style='text-align:center; color:#4a4a8c;'>Paste the link to generate QR Code</h2>",
    unsafe_allow_html=True,
)

# 🔗 Input box
link = st.text_input("Enter your URL here:")

# 📌 Generate QR button
if st.button("Generate QR Code"):
    if link.strip() == "":
        st.warning("⚠️ Please enter a valid link.")
    else:
        # QR code create
        qr = pyqrcode.create(link)

        # Save QR in memory as PNG
        buffer = BytesIO()
        qr.png(buffer, scale=8)
        qr_data = buffer.getvalue()

        # Show QR on web
        st.image(qr_data, caption="Here is your QR Code", use_container_width=False)

        # Download button
        st.download_button(
            label="⬇️ Download QR Code",
            data=qr_data,
            file_name="QRCode.png",
            mime="image/png",
        )
