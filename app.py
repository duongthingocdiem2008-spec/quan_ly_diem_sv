import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
data ={"Họ tên":["Dương Thị Ngọc Diễm","Nguyễn Khải Linh","Bạch Khánh Đoan",
                 "Dương Gia Bảo","Nguyễn Văn An","Lê Hoàng Cường","Đặng Thu Hà","Bùi Quang Huy","Đỗ Ngọc Lan","Hà Việt Hoàng"]
       ,"Chuyên cần":[9.0,8.5,9.0,7.0,6.5,5.5,3.5,8.5,7.5,10],
       "Giữa kỳ":[8.5,9.0,8.0,7.5,6.0,7.0,5.5,6.5,6.5,9.0],
       "Cuối kỳ":[8.0,8.25,8.5,8.0,7.5,6.5,5.0,7.0,7.5,9.0]}
df= pd.DataFrame(data)
df["Tong_ket"]=(0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"])
def xep_loai(diem):
     if diem >= 8.5:
      return "Giỏi"
     elif diem >= 7.0:
      return "Khá"
     elif diem >= 5.0:
      return "Trung bình"
     else:
      return "Yếu"
df["Xep_loai"]= df["Tong_ket"].apply(xep_loai)
diem_tb_lop = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5.0).sum()
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.subheader("Bảng điểm sinh viên")
df_hien_thi = df.rename(columns={"Tong_ket":"Tổng kết", "Xep_loai":"Xếp lại"})
st.dataframe(df_hien_thi, use_container_width=True)
st.subheader("Thống kê kết quả học tập")
st.write(f"- Điểm tổng kết trung bình của lớp: {diem_tb_lop:.2f}")
st.write(f"- Sinh viên có điểm tổng kết cao nhất: {sv_cao_nhat['Họ tên']}({sv_cao_nhat['Tong_ket']} điểm)")
st.write(f"- Sinh viên có điểm tổng kết thấp nhất: {sv_thap_nhat['Họ tên']}({sv_thap_nhat['Tong_ket']} điểm)")
st.write(f"- Số sinh viên đạt ( điểm tổng kết >= 5): {so_sv_dat}/{len(df)} sinh viên")
st.subheader("Tra cứu thông tin sinh viên")
sv_duoc_chon = st.selectbox("Chọn một sinh viên:", df["Họ tên"])
chi_tiet = df[df["Họ tên"] == sv_duoc_chon].iloc[0]
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Chuyên cần", chi_tiet.get("Chuyên cần", "-"))
col2.metric("Giữa kỳ", chi_tiet.get("Giữa kỳ", "-"))
col3.metric("Cuối kỳ", chi_tiet.get("Cuối kỳ", "-"))
col4.metric("Tổng kết", chi_tiet.get("Tổng kết", "-"))
col5.metric("Xếp loại", chi_tiet.get("Xếp loại", "-"))
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ tên"], df["Tong_ket"], color="#2b7bba")
ax.invert_yaxis()
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_xlim(0, 10)
for i, v in enumerate(df["Tong_ket"]):
  ax.text(v + 0.15, i, str(v), va="center")
st.pyplot(fig)
st.divider()
st.caption("Người tạo ứng dụng: Dương Thị Ngọc Diễm - MSSV:051308005274")
