# Nama Aplikasi
Aplikasi Sederhana untuk mempermudah pembagian tagihan/split bill (CodeSyn) saat makan dan nongkrong dengan teman.
# Fitur Utama Aplikasi
- Manajemen Sesi Data: Menyimpan daftar pesanan sementara pakai st.session_state biar datanya nggak hilang tiap kali halaman me-refresh otomatis.
- Formulir Input & Validasi: Input nama, menu, harga, dan porsi yang dicek otomatis biar nggak ada kolom kosong atau harga nol/minus.
- Kalkulasi Subtotal Otomatis: Langsung mengalikan harga satuan dengan jumlah porsi saat pesanan ditambahkan.
- Tabel Rekapitulasi Pesanan: Menampilkan seluruh item yang masuk dalam bentuk tabel interaktif pakai library Pandas dan st.dataframe.
- Ringkasan Total Kotor: Kartu metrik khusus (st.metric) buat nampilin total belanja sebelum kena pajak atau diskon.
- Pengaturan Pajak, Layanan & Diskon: Input dinamis buat ngatur persen pajak (default 10%), biaya layanan (default 5%), dan potongan diskon (Rp), lengkap dengan validasi biar diskon nggak melebihi total tagihan.
- Pengelompokan per Anggota: Otomatis menggabungkan beberapa pesanan berbeda yang dipesan oleh orang yang sama.
- Pembagian Tagihan Proporsional: Menghitung beban pajak, layanan, dan diskon per orang berdasarkan rasio belanja masing-masing (bukan dibagi rata).
- Pembagian Tagihan Proporsional: Menghitung beban pajak, layanan, dan diskon per orang berdasarkan rasio belanja masing-masing (bukan dibagi rata).
# Teknologi Utama
Editor : VsCode
Bahasa : Python
Framework & Library :  Streamlit & Pandas
# Strukut Folder
.
├── app.py
├── logika.py
├── requirements.txt
└── README.md
# Cara Menjalankan Program
1. Buka folder proyek melalui VS Code.
2. Buka terminal
3. Install library yang dibutuhkan:
 - pip install -r requirements.txt
 - py -m streamlit run app.py

