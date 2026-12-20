
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang web
st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="📚", layout="wide")

# Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng theo dõi và thống kê kết quả học tập")

# Tạo dữ liệu sinh viên
tieude = ["Họ và tên", "Điểm chuyên cần", "Điểm giữa kỳ", "Điểm cuối kỳ"]
nguoi1 = ["An", 9, 9, 10]
nguoi2 = ["Bình", 8, 7, 8]
nguoi3 = ["Chi", 5, 6, 5]
nguoi4 = ["Dũng", 4, 3, 4]
nguoi5 = ["Hà", 10, 9, 9]
nguoi6 = ["Lan", 6, 5, 6]
nguoi7 = ["Minh", 7, 8, 7]
nguoi8 = ["Nam", 3, 5, 4]
nguoi9 = ["Phúc", 8, 9, 7]
nguoi10 = ["Trang", 9, 10, 8]
ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]

# Tạo DataFrame
df = pd.DataFrame(ds, columns=tieude)
df.insert(0, "STT", range(1, 11))

# Tính điểm tổng kết
tongket = []
def tinh(nguoi):
    dtk = nguoi[1]*0.2 + nguoi[2]*0.3 + nguoi[3]*0.5
    return round(dtk, 1)
for item in ds:
    dtk = tinh(item)
    tongket.append(dtk)
df["Tong_ket"] = tongket

# Xếp loại sinh viên
def xeploai(dtk):
    if dtk >= 8.5:
        return "Giỏi"
    elif 7.0 <= dtk < 8.5:
        return "Khá"
    elif 5.0 <= dtk < 7.0:
        return "Trung bình"
    else:
        return "Yếu"
xeploai_ds = []
for item in tongket:
    loai = xeploai(item)
    xeploai_ds.append(loai)
df["Xep_loai"] = xeploai_ds

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm sinh viên")
df_hienthi = df.rename(columns={"Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"})
st.dataframe(df_hienthi, hide_index=True, use_container_width=True)

# Thống kê kết quả
st.subheader("2. Thống kê kết quả học tập")
dtb = df["Tong_ket"].mean()
diemcao = df["Tong_ket"].max()
diemthap = df["Tong_ket"].min()
vitri_cao = df["Tong_ket"].idxmax()
vitri_thap = df["Tong_ket"].idxmin()
tencao = df.loc[vitri_cao, "Họ và tên"]
tenthap = df.loc[vitri_thap, "Họ và tên"]
dem = 0
for item in tongket:
    if item >= 5:
        dem = dem + 1
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình", round(dtb, 1))
c2.metric("Điểm cao nhất", diemcao, tencao)
c3.metric("Điểm thấp nhất", diemthap, tenthap)
c4.metric("Số sinh viên đạt", str(dem) + "/10")

# Chọn sinh viên
st.subheader("3. Tra cứu thông tin sinh viên")
tenchon = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sinhvien = df[df["Họ và tên"] == tenchon].iloc[0]
st.write("Thông tin sinh viên:", tenchon)
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sinhvien["Điểm chuyên cần"])
c2.metric("Giữa kỳ", sinhvien["Điểm giữa kỳ"])
c3.metric("Cuối kỳ", sinhvien["Điểm cuối kỳ"])
c4.metric("Tổng kết", sinhvien["Tong_ket"])
c5.metric("Xếp loại", sinhvien["Xep_loai"])

# Biểu đồ điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
cot = ax.barh(df["Họ và tên"], df["Tong_ket"])
ax.bar_label(cot, fmt="%.1f", padding=5)
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên sinh viên")
ax.set_xlim(0, 11)
ax.invert_yaxis()
st.pyplot(fig)
plt.close(fig)

# Thông tin người tạo ứng dụng
st.divider()
st.markdown("""<div style="text-align:center; color:gray; font-size:12px;">Người thực hiện: Trương Phạm Như Anh | MSSV: 082308002733</div>""", unsafe_allow_html=True)
