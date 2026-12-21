import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu
data = {
    "Họ và tên": [
        "Nguyễn Văn An", "Trần Thị Bình", "Lê Hoàng Cường", "Phạm Minh Dũng", "Hoàng Thị Em",
        "Vũ Quốc Giang", "Đặng Thu Hà", "Bùi Đức Hùng", "Đỗ Mai Lan", "Ngô Thanh Tùng"
    ],
    "Điểm chuyên cần": [9.0, 8.5, 7.0, 10.0, 8.0, 6.5, 9.5, 7.5, 8.5, 9.0],
    "Điểm giữa kỳ":    [8.0, 7.5, 6.0, 9.0,  7.0, 5.5, 8.5, 6.5, 8.0, 7.5],
    "Điểm cuối kỳ":    [8.5, 8.0, 6.5, 9.5,  7.5, 6.0, 9.0, 7.0, 8.5, 8.0]
}
df = pd.DataFrame(data)

# 2. Tính tổng kết
df["Tong_ket"] = 0.2 * df["Điểm chuyên cần"] + 0.3 * df["Điểm giữa kỳ"] + 0.5 * df["Điểm cuối kỳ"]

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Hiển thị thống kê
st.subheader("Thống kê")
diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5.0).sum()

col1, col2 = st.columns(2)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (≥ 5)", f"{so_dat}/{len(df)}")
st.write(f"**Sinh viên điểm cao nhất:** {sv_cao['Họ và tên']} ({sv_cao['Tong_ket']:.2f})")
st.write(f"**Sinh viên điểm thấp nhất:** {sv_thap['Họ và tên']} ({sv_thap['Tong_ket']:.2f})")

# 5. Danh sách xổ xuống (Selectbox) tra cứu sinh viên
st.subheader("Tra cứu thông tin sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sv = df[df["Họ và tên"] == ten_chon].iloc[0]

st.write(f"- **Điểm chuyên cần:** {sv['Điểm chuyên cần']}")
st.write(f"- **Điểm giữa kỳ:** {sv['Điểm giữa kỳ']}")
st.write(f"- **Điểm cuối kỳ:** {sv['Điểm cuối kỳ']}")
st.write(f"- **Điểm tổng kết:** {sv['Tong_ket']:.2f}")
st.write(f"- **Xếp loại:** {sv['Xep_loai']}")

# 6. Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
st.bar_chart(df.set_index("Họ và tên")["Tong_ket"])

# 7. Họ tên và MSSV ở cuối trang (chữ nhỏ)
st.markdown("---")
st.caption("Người tạo ứng dụng: Trần Mỹ Duyên - MSSV: 082308006244")
