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
print(" BẢNG ĐIỂM SINH VIÊN ")
display(df)
diem_tb_lop = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5.0).sum()
print("\n=== THỐNG KÊ LỚP HỌC ===")
print(f"- Điểm tổng kết trung bình của lớp: {diem_tb_lop:.2f}")
print(f"- Sinh viên điểm cao nhất: {sv_cao_nhat['Họ tên']} ({sv_cao_nhat['Tong_ket']} điểm)")
print(f"- Sinh viên điểm thấp nhất: {sv_thap_nhat['Họ tên']}({sv_thap_nhat['Tong_ket']} điểm)")
print(f"- Số sinh viên đạt (>=5.0): {so_sv_dat}/{len(df)} sinh viên\n")
plt.figure(figsize=(9, 5))
bars = plt.barh(df["Họ tên"], df["Tong_ket"], color="#2b7bba")
plt.gca().invert_yaxis()
plt.title("Biểu đồ điểm tổng kết của 10 sinh viên", fontweight="bold")
plt.xlabel("Điểm tổng kết")
plt.ylabel("Họ và tên sinh viên")
plt.xlim(0, 10)
for i, v in enumerate (df["Tong_ket"]):
  plt.text(v + 0.15, i, str(v), va="center")
plt.tight_layout()
plt.show()
st.divider()
st.caption("Người tạo ứng dụng: Dương Thị Ngọc Diễm - MSSV:051308005274")
