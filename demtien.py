import streamlit as st

# Cấu hình trang
st.set_page_config(
    page_title="App Kiểm Đếm Tiền", page_icon="💵", layout="centered"
)

# Tùy chỉnh CSS tối ưu chiều cao cho iPhone X (375x812)
st.markdown(
    """
    <style>
        /* Thu gọn lề toàn trang */
        .block-container {
            padding-top: 0.45rem !important;
            padding-bottom: 0.45rem !important;
            padding-left: 0.65rem !important;
            padding-right: 0.65rem !important;
            max-width: 100% !important;
        }

        /* Giảm khoảng cách dọc giữa các thành phần */
        [data-testid="stVerticalBlock"] {
            gap: 0.22rem !important;
        }

        /* Thu gọn tiêu đề & mô tả */
        h1 {
            font-size: 1.15rem !important;
            line-height: 1.2 !important;
            margin: 0 0 0.1rem 0 !important;
            padding: 0 !important;
            text-align: center;
        }
        .sub-hint {
            font-size: 0.78rem;
            color: #666;
            text-align: center;
            margin: 0 0 0.25rem 0;
        }

        /* Căn giữa theo chiều dọc cho mỗi hàng mệnh giá */
        [data-testid="stHorizontalBlock"] {
            align-items: center !important;
            gap: 0.35rem !important;
            margin-bottom: 0 !important;
        }
        [data-testid="column"] {
            display: flex !important;
            align-items: center !important;
            padding: 0 !important;
            min-height: unset !important;
        }

        /* Chữ mệnh giá gọn gàng */
        .menh-gia-text {
            font-size: 0.92rem;
            font-weight: 700;
            margin: 0;
            line-height: 1.1;
            white-space: nowrap;
        }

        /* Thu nhỏ chiều cao ô number_input và nút +/- */
        [data-testid="stNumberInput"] {
            margin-bottom: 0 !important;
        }
        [data-testid="stNumberInput"] > div {
            min-height: 30px !important;
            height: 30px !important;
        }
        [data-testid="stNumberInput"] input {
            min-height: 30px !important;
            height: 30px !important;
            padding-top: 0.1rem !important;
            padding-bottom: 0.1rem !important;
            font-size: 0.88rem !important;
        }
        [data-testid="stNumberInput"] button {
            height: 30px !important;
            width: 30px !important;
            padding: 0 !important;
        }

        /* Thu gọn đường kẻ ngang */
        hr {
            margin: 0.3rem 0 !important;
        }

        /* Khối tổng tiền gọn */
        .total-box {
            text-align: center;
            line-height: 1.2;
            margin: 0.15rem 0 0.25rem 0;
        }
        .total-label {
            font-size: 0.85rem;
            font-weight: 600;
        }
        .total-value {
            font-size: 1.15rem;
            font-weight: 700;
            color: #16a34a;
        }

        /* Nút Reset gọn */
        div.stButton > button {
            width: 100%;
            border-radius: 7px;
            min-height: 32px !important;
            height: 32px !important;
            padding: 0.15rem 0.5rem !important;
            font-size: 0.85rem !important;
        }
    </style>
""",
    unsafe_allow_html=True,
)

st.title("💵 Kiểm Đếm Tiền Mặt")
st.markdown(
    "<p class='sub-hint'>Nhập số lượng tờ cho từng mệnh giá:</p>",
    unsafe_allow_html=True,
)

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
    col1, col2 = st.columns([0.85, 2.15])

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
    f"""
    <div class='total-box'>
        <span class='total-label'>Tổng cộng: </span>
        <span class='total-value'>{tong_tien:,.0f} VNĐ</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# 2. Nút Reset
if st.button("🔄 Đặt lại (Reset)"):
    st.session_state.reset_clicked = True
    st.rerun()
