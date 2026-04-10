import streamlit as st
import pandas as pd

# --- การตั้งค่าหน้าตาแอป ---
st.set_page_config(page_title="EV Bat Match", page_icon="🔋", layout="centered")

# --- สไตล์การตกแต่ง (CSS) ให้ดูทันสมัย ---
st.markdown("""
    <style>
    .main { background-color: #ffffff; color: #111111; }
    .stButton>button { width: 100%; border-radius: 20px; background-color: #2e7d32; color: white; }
    .price-card { padding: 15px; border-radius: 10px; background-color: #f9f9f9; border: 1px solid #2e7d32; margin-bottom: 10px; color: #111111; }
    </style>
    """, unsafe_allow_html=True)

# --- 1. ฐานข้อมูลจำลอง (ข้อมูลจริงเบื้องต้น) ---
cars = {
    "BYD Atto 3": {"spec": "AGM DIN45", "center_price": 5500, "info": "แนะนำ AGM เพื่อรองรับระบบไฟเลี้ยงคอมพิวเตอร์ตอนดับเครื่อง"},
    "Tesla Model 3": {"spec": "Lithium/AGM 12V", "center_price": 7800, "info": "ระบบ Sentry Mode กินไฟสูง แนะนำแบตเตอรี่คุณภาพสูงเท่านั้น"},
    "Neta V": {"spec": "Maintenance Free NS40", "center_price": 2800, "info": "สเปกมาตรฐาน ประหยัดและดูแลรักษาง่าย"},
    "ORA Good Cat": {"spec": "AGM DIN45", "center_price": 5200, "info": "เน้นแบตเตอรี่ที่จ่ายไฟนิ่งเพื่อถนอมเซนเซอร์รอบคัน"}
}

shops = [
    {"name": "โชคชัยแบตเตอรี่ (สงขลา)", "price_mod": -1500, "dist": "2.5 กม.", "star": "⭐⭐⭐⭐⭐"},
    {"name": "มิตรภาพแบตเตอรี่ (หาดใหญ่)", "price_mod": -1800, "dist": "5.0 กม.", "star": "⭐⭐⭐⭐"},
    {"name": "EV Shop Online", "price_mod": -2200, "dist": "ส่งพัสดุ 2 วัน", "star": "⭐⭐⭐"}
]

# --- 2. ส่วนแสดงผล (UI) ---
st.image("https://img5.pic.in.th/file/secure-sv1/battery-icon.png", width=100) # สมมติไอคอน
st.title("🔋 EV Bat Match")
st.markdown("### *คู่คิด เลือกแบตที่ใช่ ในราคาที่ชอบ*")

st.divider()

# ขั้นตอนที่ 1: เลือกรถ
selected_car = st.selectbox("🚗 เลือกรุ่นรถของคุณ:", list(cars.keys()))

if selected_car:
    car_info = cars[selected_car]
    
    # แสดงสเปกที่ Smart Matching เลือกให้
    st.success(f"✅ **Smart Match สำเร็จ!** แบตเตอรี่ที่เหมาะสมคือ: **{car_info['spec']}**")
    st.caption(f"💡 *Insight: {car_info['info']}*")
    
    st.write("---")
    st.subheader("💰 เปรียบเทียบราคาที่ดีที่สุด")
    
    # คำนวณและแสดงราคา
    center_p = car_info['center_price']
    
    for shop in shops:
        final_price = center_p + shop['price_mod']
        save_money = center_p - final_price
        
        with st.container():
            st.markdown(f"""
            <div class="price-card">
                <b>📍 {shop['name']}</b> ({shop['star']})<br>
                ระยะทาง: {shop['dist']} | <b>ราคา: {final_price:,.0f} บาท</b><br>
                <span style='color: #4caf50;'>ประหยัดได้: {save_money:,.0f} บาท</span>
            </div>
            """, unsafe_allow_html=True)

    # ขั้นตอนที่ 3: ปุ่มแอ็คชั่น
    if st.button(f"จองคิวเปลี่ยนแบต {selected_car} ทันที"):
        st.balloons()
        st.success("✅ ส่งข้อมูลให้ช่างในพื้นที่สงขลาเรียบร้อย! ช่างจะติดต่อกลับภายใน 5 นาที")

st.divider()
st.info("📌 **จุดเด่น:** ข้อมูลตรงรุ่น 100% | ประกันไม่ขาด | ราคาถูกกว่าศูนย์")
