
import streamlit as st
from PIL import Image, ImageOps, ImageEnhance
import io
import os
import numpy as np
import easyocr

# --- 1. CONFIG & THEME ---
st.set_page_config(page_title="Pro Edit 2026", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f9f9f9; }
    section[data-testid="stSidebar"] { background-color: #1e1e24; color: white; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #3b82f6; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. SESSION STATE & AI LOADING ---
if "refresh" not in st.session_state:
    st.session_state.refresh = 0

@st.cache_resource
def load_ocr_model():
    return easyocr.Reader(['en'])

reader = load_ocr_model()

def clear_all():
    st.session_state.refresh += 1
    st.rerun()

# --- 3. SIDEBAR (The Control Panel) ---
with st.sidebar:
    st.title("🛠️ Image Studio")
    
    mode = st.radio("Input Source:", ["📁 Local File", "📷 Logitech C270"])
    
    source_img = None
    if mode == "📁 Local File":
        # Allowing all common image types
        source_img = st.file_uploader("Import Image", type=["jpg", "jpeg", "png", "webp", "bmp", "gif"], key=f"file_{st.session_state.refresh}")
    else:
        source_img = st.camera_input("Take a Snapshot", key=f"cam_{st.session_state.refresh}")
    
    if source_img:
        st.divider()
        with st.expander("📐 Dimensions & Orientation", expanded=True):
            scale = st.slider("Scale %", 10, 200, 100)
            angle = st.slider("Rotation", -180, 180, 0)
            flip_h = st.checkbox("Flip Horizontal")
            flip_v = st.checkbox("Flip Vertical")

        with st.expander("🎨 Color & Filters", expanded=False):
            is_bw = st.checkbox("Grayscale Mode")
            contrast = st.slider("Contrast", 0.5, 2.0, 1.0)
            brightness = st.slider("Brightness", 0.5, 2.0, 1.0)
            invert = st.checkbox("Invert Colors")

        with st.expander("📝 AI Text Scanner", expanded=False):
            do_ocr = st.button("🔍 Run OCR Scan")

        st.divider()
        if st.button("🗑️ Clear Workspace"):
            clear_all()

# --- 4. MAIN WORKSPACE ---
if source_img:
    img = Image.open(source_img)
    w, h = img.size
    
    # Apply Resize
    if scale != 100:
        new_size = (int(w * scale/100), int(h * scale/100))
        img = img.resize(new_size, Image.LANCZOS)
    
    # Apply Rotation
    if angle != 0:
        img = img.rotate(angle, expand=True)
        
    # Apply Flips
    if flip_h: img = ImageOps.mirror(img)
    if flip_v: img = ImageOps.flip(img)
    
    # Apply Enhancements
    if contrast != 1.0 or brightness != 1.0:
        img = img.convert("RGBA")
        alpha = img.getchannel('A') 
        img_rgb = img.convert('RGB')
        
        if contrast != 1.0:
            img_rgb = ImageEnhance.Contrast(img_rgb).enhance(contrast)
        if brightness != 1.0:
            img_rgb = ImageEnhance.Brightness(img_rgb).enhance(brightness)
        
        img = img_rgb.convert('RGBA')
        img.putalpha(alpha)
        
    if is_bw:
        img = img.convert("L")
    if invert:
        if img.mode == 'RGBA':
            r,g,b,a = img.split()
            rgb_image = Image.merge('RGB', (r,g,b))
            inverted_image = ImageOps.invert(rgb_image)
            r2,g2,b2 = inverted_image.split()
            img = Image.merge('RGBA', (r2,g2,b2,a))
        else:
            img = ImageOps.invert(img.convert("RGB"))

    st.image(img, use_container_width=False)

    # OCR Execution
    if 'do_ocr' in locals() and do_ocr:
        with st.spinner("AI Reading..."):
            img_for_ocr = np.array(img.convert("RGB"))
            ocr_result = reader.readtext(img_for_ocr, detail=0)
            
            if ocr_result:
                st.success("Text Extracted!")
                extracted_text = "\n".join(ocr_result)
                st.text_area("Scan Results", extracted_text, height=150)
                st.download_button("📥 Save .txt", extracted_text, file_name="scanned_text.txt")

    # --- 5. UPDATED EXPORT SECTION ---
    st.divider()
    st.subheader("📤 Export Settings")
    
    # User selects the format they want
    export_fmt = st.selectbox("Choose Export Format", ["PNG", "JPEG", "WEBP"], index=0)
    
    # Preparation for Export (Handle JPEG compatibility)
    if export_fmt == "JPEG" and img.mode in ("RGBA", "P"):
        final_img = img.convert("RGB")
    else:
        final_img = img

    # Save to Buffer
    buf = io.BytesIO()
    final_img.save(buf, format=export_fmt, quality=95)
    byte_im = buf.getvalue()
    
    c1, c2 = st.columns(2)
    with c1:
        st.download_button(
            label=f"Download {export_fmt}", 
            data=byte_im, 
            file_name=f"pro_edit_export.{export_fmt.lower()}",
            mime=f"image/{export_fmt.lower()}"
        )
        
    with c2:
        save_path = r"C:/Users/amitm/OneDrive/Documents/Reyansh/Python Scripts/images"
        if st.button("Save to Local Gallery"):
            try:
                if not os.path.exists(save_path): os.makedirs(save_path)
                num = len(os.listdir(save_path)) + 1
                file_full_path = os.path.join(save_path, f"pro_edit_{num}.{export_fmt.lower()}")
                final_img.save(file_full_path, format=export_fmt)
                st.success(f"Saved to Gallery as {export_fmt}!")
            except Exception as e:
                st.error(f"Error saving: {e}")
else:
    st.info("Upload or use your Logitech C270 to begin.")
