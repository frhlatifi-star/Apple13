import streamlit as st
from PIL import Image
import numpy as np

# ------------------------------
# تحلیل تصویر نهال
# ------------------------------
def analyze_image(image: Image.Image):
    """تحلیل ساده تصویر و ارائه پیشنهاد مراقبتی"""
    img_array = np.array(image)
    avg_brightness = img_array.mean()

    if avg_brightness < 80:
        return "تصویر تاریک است. نور کافی برای رشد نهال لازم است."
    elif avg_brightness > 180:
        return "تصویر خیلی روشن است. احتمالاً نهال در معرض نور شدید خورشید قرار دارد."
    else:
        return "شرایط نوری نهال مناسب به نظر می‌رسد."

# ------------------------------
# رابط کاربری
# ------------------------------
st.set_page_config(page_title="تحلیل نهال هوشمند 🌱", layout="centered")

st.title("🌱 اپلیکیشن تحلیل وضعیت نهال")
st.markdown("این ابزار به شما کمک می‌کند تا از روی تصویر، وضعیت نهال خود را بررسی کنید.")

uploaded_file = st.file_uploader("📸 تصویر نهال خود را بارگذاری کنید:", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="تصویر بارگذاری‌شده", use_column_width=True)

    st.subheader("🔎 تحلیل سیستم:")
    result = analyze_image(image)
    st.success(result)

    # پیشنهاد مرحله بعد
    st.subheader("📋 پیشنهاد مرحله بعد:")
    st.info("می‌توانید تصاویر برگ یا شاخه را مرحله به مرحله آپلود کنید تا نیاز به هرس یا مراقبت‌های دیگر مشخص شود.")
else:
    st.warning("لطفاً یک تصویر از نهال بارگذاری کنید تا تحلیل انجام شود.")
