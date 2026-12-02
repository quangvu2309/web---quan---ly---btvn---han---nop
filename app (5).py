
import streamlit as st
from datetime import date

st.set_page_config(page_title="Bài tập về nhà", page_icon="🦖")

if "hoc_sinh" not in st.session_state:
    st.session_state.hoc_sinh = []     
if "bai_tap" not in st.session_state:
    st.session_state.bai_tap = []      
hoc_sinh = st.session_state.hoc_sinh
bai_tap = st.session_state.bai_tap

def ngay_con_lai(bai):
    """Còn bao nhiêu ngày tới hạn nộp (số âm = quá hạn)."""
    return (bai["han_nop"] - date.today()).days

def chua_nop(bai):
    """Danh sách học sinh chưa nộp bài này."""
    ket_qua = []
    for ten in hoc_sinh:
        if ten not in bai["da_nop"]:
            ket_qua.append(ten)
    return ket_qua
st.title("📚 Quản lý bài tập về nhà")
tab1, tab2 = st.tabs(["✅ Học sinh nộp bài", "⏰ Deadline bài tập"])


with tab1:
    if len(bai_tap) == 0 or len(hoc_sinh) == 0:
        st.info("Hãy thêm học sinh (bên trái) và bài tập (tab Deadline) trước nhé!")
    else:
        so_thu_tu = st.selectbox(
            "Chọn bài tập",
            range(len(bai_tap)),
            format_func=lambda i: bai_tap[i]["mon"] + " - " + bai_tap[i]["noi_dung"],
        )
        bai = bai_tap[so_thu_tu]
        da_nop_moi = []
        for ten in hoc_sinh:
            ma_o_tick = bai["mon"] + bai["noi_dung"] + ten   # tên riêng cho mỗi ô
            if st.checkbox(ten, value=(ten in bai["da_nop"]), key=ma_o_tick):
                da_nop_moi.append(ten)
        bai["da_nop"] = da_nop_moi

        # Báo kết quả
        st.write("Đã nộp:", len(bai["da_nop"]), "/", len(hoc_sinh), "bạn")
        if len(chua_nop(bai)) > 0:
            st.error("❌ Chưa nộp: " + ", ".join(chua_nop(bai)))
        else:
            st.success("🎉 Cả lớp đã nộp đủ!")
with tab2:
    st.subheader("Thêm bài tập mới")
    mon = st.selectbox("Môn học", ["Toán", "Văn", "Tiếng Anh", "Lý", "Hóa", "Sinh", "Sử", "Địa"])
    noi_dung = st.text_input("Nội dung bài tập")
    han_nop = st.date_input("Hạn nộp")

    if st.button("➕ Thêm bài tập"):
        if noi_dung == "":
            st.warning("Bạn chưa nhập nội dung!")
        else:
            bai_tap.append({"mon": mon, "noi_dung": noi_dung, "han_nop": han_nop, "da_nop": []})
            st.rerun()

    st.subheader("Danh sách bài tập")
    for bai in bai_tap:
        so_ngay = ngay_con_lai(bai)
        if so_ngay < 0:
            trang_thai = "🔴 Quá hạn " + str(-so_ngay) + " ngày"
        elif so_ngay <= 1:
            trang_thai = "🟠 Sắp hết hạn!"
        else:
            trang_thai = "🟢 Còn " + str(so_ngay) + " ngày"
        st.write("**" + bai["mon"] + "** - " + bai["noi_dung"] + " | hạn " + str(bai["han_nop"]) + " | " + trang_thai)

    if len(bai_tap) > 0:
        vi_tri_xoa = st.selectbox(
            "Chọn bài muốn xóa",
            range(len(bai_tap)),
            format_func=lambda i: bai_tap[i]["mon"] + " - " + bai_tap[i]["noi_dung"],
            key="chon_xoa",
        )
        if st.button("🗑️ Xóa bài tập"):
            bai_tap.pop(vi_tri_xoa)
            st.rerun()
cam_xuc = "😄"
loi_nhan = "Mọi thứ đều ổn, giỏi quá! 🌟"
for bai in bai_tap:
    if len(chua_nop(bai)) > 0 and ngay_con_lai(bai) <= 1:
        cam_xuc = "😰"
        loi_nhan = "Sắp hết hạn bài " + bai["mon"] + " mà còn bạn chưa nộp!"
for bai in bai_tap:
    if len(chua_nop(bai)) > 0 and ngay_con_lai(bai) < 0:
        cam_xuc = "😢"
        loi_nhan = "Huhu, bài " + bai["mon"] + " quá hạn rồi mà còn bạn chưa nộp..."
with st.sidebar:
    st.markdown("<h1 style='text-align:center;font-size:90px'>🦖</h1>", unsafe_allow_html=True)
    st.info(cam_xuc + " " + loi_nhan)
    st.subheader("👩‍🎓 Học sinh")
    ten_moi = st.text_input("Tên học sinh mới")
    if st.button("➕ Thêm học sinh"):
        if ten_moi != "" and ten_moi not in hoc_sinh:
            hoc_sinh.append(ten_moi)
            st.rerun()
    if len(hoc_sinh) > 0:
        st.write("Danh sách:", ", ".join(hoc_sinh))
        ten_xoa = st.selectbox("Chọn học sinh muốn xóa", hoc_sinh)
        if st.button("🗑️ Xóa học sinh"):
            hoc_sinh.remove(ten_xoa)
            st.rerun()