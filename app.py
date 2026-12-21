import streamlit as st
import pandas as pd

# =====================================
# KONFIGURASI APLIKASI
# =====================================

st.set_page_config(
    page_title="Split Bill - CodeSyn",
    page_icon="💰",
    layout="wide"
)

# =====================================
# DESAIN CSS APLIKASI
# =====================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #faf7ff, #fff5fa);
    color: #302747;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1 {
    color: #65439b !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #7049a8 !important;
    font-weight: 700 !important;
}

p, label {
    color: #514660;
}

div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #eadcf5;
    box-shadow: 0 5px 20px rgba(100, 67, 155, 0.08);
}

.stTextInput input,
.stNumberInput input {
    border: 1px solid #dfcbed;
    border-radius: 10px;
    background: #fffaff;
}

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #8056b5, #c477b4);
    color: white !important;
    border: none;
    border-radius: 11px;
    min-height: 42px;
    font-weight: 600;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #694399;
    color: white !important;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #eadcf5;
    border-radius: 15px;
    padding: 18px;
    box-shadow: 0 3px 12px rgba(100, 67, 155, 0.06);
}

div[data-testid="stMetricValue"] {
    color: #65439b;
    font-weight: 800;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #eadcf5;
    border-radius: 13px;
    overflow: hidden;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

hr {
    border-color: #e9dcef;
    margin-top: 25px;
    margin-bottom: 25px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# JUDUL APLIKASI
# =====================================

st.title("💰 Aplikasi Split Bill")
st.subheader("Kelompok 14 - CodeSyn")

st.write(
    "Aplikasi untuk membagi tagihan makan bersama "
    "secara mudah, cepat, adil, dan transparan."
)

st.divider()


# =====================================
# MENYIMPAN DATA
# =====================================

if "pesanan" not in st.session_state:
    st.session_state.pesanan = []


# =====================================
# FUNGSI FORM INPUT
# =====================================

def tampilkan_form_input():

    st.header("1. Form Input Pesanan")

    with st.form("form_pesanan"):

        nama = st.text_input(
            "Nama anggota",
            placeholder="Contoh: Rafi"
        )

        makanan = st.text_input(
            "Nama makanan/minuman",
            placeholder="Contoh: Nasi Goreng"
        )

        kolom1, kolom2 = st.columns(2)

        with kolom1:
            harga = st.number_input(
                "Harga satuan (Rp)",
                min_value=0,
                step=1000
            )

        with kolom2:
            jumlah = st.number_input(
                "Jumlah pesanan",
                min_value=1,
                step=1
            )

        tombol = st.form_submit_button(
            "➕ Tambah Pesanan",
            use_container_width=True
        )

        if tombol:

            if nama.strip() == "" or makanan.strip() == "":
                st.error(
                    "Nama anggota dan makanan wajib diisi."
                )

            elif harga <= 0:
                st.error("Harga harus lebih dari nol.")

            else:

                subtotal = harga * jumlah

                data = {
                    "Nama Anggota": nama.strip(),
                    "Pesanan": makanan.strip(),
                    "Harga": harga,
                    "Jumlah": jumlah,
                    "Subtotal": subtotal
                }

                st.session_state.pesanan.append(data)

                st.success(
                    "Pesanan berhasil ditambahkan!"
                )


# =====================================
# FUNGSI TABEL RINGKASAN
# =====================================

def tampilkan_tabel_ringkasan():

    st.header("2. Tabel Ringkasan Pesanan")

    if len(st.session_state.pesanan) == 0:

        st.info(
            "Belum ada pesanan yang dimasukkan."
        )

    else:

        df = pd.DataFrame(
            st.session_state.pesanan
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        total = sum(
            item["Subtotal"]
            for item in st.session_state.pesanan
        )

        st.metric(
            "Total Pesanan",
            f"Rp {total:,.0f}"
        )


# =====================================
# PERHITUNGAN SPLIT BILL
# =====================================

def hitung_pembayaran():

    if not st.session_state.pesanan:
        return

    st.header("3. Perhitungan Pembagian Tagihan")

    kolom1, kolom2, kolom3 = st.columns(3)

    with kolom1:
        pajak = st.number_input(
            "Pajak (%)",
            min_value=0.0,
            max_value=100.0,
            value=10.0,
            key="pajak"
        )

    with kolom2:
        layanan = st.number_input(
            "Biaya layanan (%)",
            min_value=0.0,
            max_value=100.0,
            value=5.0,
            key="layanan"
        )

    with kolom3:
        diskon = st.number_input(
            "Diskon (Rp)",
            min_value=0,
            value=0,
            step=1000,
            key="diskon"
        )

    total = sum(
        item["Subtotal"]
        for item in st.session_state.pesanan
    )

    total_pajak = total * pajak / 100
    total_layanan = total * layanan / 100

    total_tagihan = (
        total
        + total_pajak
        + total_layanan
        - diskon
    )

    if diskon > total + total_pajak + total_layanan:
        st.error(
            "Diskon tidak boleh melebihi total tagihan."
        )
        return

    st.write("### Hasil Pembayaran")

    hasil = {}

    for item in st.session_state.pesanan:

        nama = item["Nama Anggota"]

        if nama not in hasil:
            hasil[nama] = 0

        hasil[nama] += item["Subtotal"]

    data_hasil = []

    for nama, subtotal in hasil.items():

        proporsi = subtotal / total if total > 0 else 0

        pajak_orang = total_pajak * proporsi
        layanan_orang = total_layanan * proporsi
        diskon_orang = diskon * proporsi

        pembayaran = (
            subtotal
            + pajak_orang
            + layanan_orang
            - diskon_orang
        )

        data_hasil.append({
            "Nama Anggota": nama,
            "Subtotal": round(subtotal),
            "Pajak": round(pajak_orang),
            "Layanan": round(layanan_orang),
            "Diskon": round(diskon_orang),
            "Total Bayar": round(pembayaran)
        })

    df_hasil = pd.DataFrame(data_hasil)

    st.dataframe(
        df_hasil,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        f"Total seluruh tagihan: Rp {total_tagihan:,.0f}"
    )


# =====================================
# MENAMPILKAN APLIKASI
# =====================================

tampilkan_form_input()

st.divider()

tampilkan_tabel_ringkasan()

st.divider()

hitung_pembayaran()


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Dibuat oleh Kelompok 14 - CodeSyn | "
    "Dasar-Dasar Pemrograman | STT Terpadu Nurul Fikri"
)