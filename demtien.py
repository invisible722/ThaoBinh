import streamlit as st

# Cấu hình trang
st.set_page_config(
    page_title="App Kiểm Đếm Tiền", page_icon="💵", layout="centered"
)

# Tùy chỉnh CSS để căn chỉnh các dòng ngang hàng và tối ưu màn hình iPhone
st.markdown(
    """
    <style>
        /* Thu gọn lề trang */
        .block-container {
            padding-top: 1rem;
            padding-bottom: 2rem;
            padding-left: 0.8rem;
            padding-right: 0.8rem;
        }
        h1 {
            font-size: 1.5rem !important;
            text-align: center;
        }
        /* Ép các cột căn giữa theo chiều dọc để chữ và ô input ngang hàng nhau */
        [data-testid="column"] {
            display: flex;
            align-items: center;
        }
        /* Tùy chỉnh lề cho chữ mệnh giá */
        .menh-gia-text {
            font-size: 1.1rem;
            font-weight: bold;
            margin: 0;
        }
        div.stButton > button {
            width: 100%;
            border-radius: 8px;
        }
    </style>
""",
    unsafe_allow_html=True,
)

st.title("💵 Kiểm Đếm Tiền Mặt")
st.write("Nhập số lượng tờ cho từng mệnh giá:")

menh_gia = [500, 200, 100, 50, 20, 10, 5, 2, 1]

# 1. Xử lý logic reset TRƯỚC KHI khởi tạo widget
if "reset_clicked" in st.session_state and st.session_state.reset_clicked:
    for mg in menh_gia:
        st.session_state[f"mg_{mg}"] = 0
    st.session_state.reset_clicked = False

# Khởi tạo giá trị mặc định cho session_state nếu chưa có
for mg in menh_gia:
    if f"mg_{mg}" not in st.session_state:
        st.session_state[f"mg_{mg}"] = 0

tong_tien = 0

for mg in menh_gia:
    # Chia tỷ lệ cột: Cột chữ mệnh giá và cột ô nhập số lượng
    col1, col2 = st.columns([1, 1.8])

    with col1:
        st.markdown(
            f"<p class='menh-gia-text'>{mg:,}k</p>", unsafe_allow_html=True
        )
    with col2:
        sl = st.number_input(
            f"Số lượng tờ {mg}k",
            min_value=0,
            step=1,
            key=f"mg_{mg}",
            label_visibility="collapsed",
        )

    thanh_tien = sl * mg * 1000
    tong_tien += thanh_tien

st.divider()

# Hiển thị kết quả tổng cộng
st.markdown(
    f"<div style='text-align: center;'><b>Tổng cộng:</b><br><span style='font-size: 1.4rem; color:green;'><b>{tong_tien:,.0f} VNĐ</b></span></div>",
    unsafe_allow_html=True,
)

st.write("")

# 2. Nút Reset
if st.button("🔄 Đặt lại (Reset)"):
    st.session_state.reset_clicked = True
    st.rerun()