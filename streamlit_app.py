import streamlit as st

# --- JUDUL APLIKASI ---
st.title("♻️ EcoTrack: Smart Waste System")
st.subheader("Manajemen Sampah Pintar TechTower")

# --- INISIALISASI DATA (Session State) ---
# Di Streamlit, kita pakai session_state agar data tidak hilang saat web refresh
if 'total_poin' not in st.session_state:
    st.session_state.total_poin = 0
if 'riwayat_sampah' not in st.session_state:
    st.session_state.riwayat_sampah = []
if 'sistem_aktif' not in st.session_state:
    st.session_state.sistem_aktif = True

# --- LOGIKA UTAMA ---

if st.session_state.sistem_aktif:
    # 1. INPUT USER
    nama_item = st.text_input("Masukkan Nama Barang:")
    jenis_sampah = st.selectbox("Pilih Jenis Sampah:", ["Organik", "Anorganik", "B3", "Nuklir"])
    tambah_tombol = st.button("Proses Sampah")

    if tambah_tombol:
        # 2. LOGIKA IF-ELIF-ELSE (Materi sebelumnya)
        if jenis_sampah == "Nuklir":
            # Simulasi BREAK: Mematikan sistem total
            st.error("!!! BAHAYA: Sampah Nuklir Terdeteksi! Sistem Dimatikan Segera !!!")
            st.session_state.sistem_aktif = False
            st.rerun()
        
        elif jenis_sampah == "Organik":
            poin = 10
            st.success(f"{nama_item} berhasil diproses. Poin: +{poin}")
        
        elif jenis_sampah == "Anorganik":
            poin = 20
            st.success(f"{nama_item} berhasil diproses. Poin: +{poin}")
        
        else: # Untuk B3
            poin = 5
            st.warning(f"{nama_item} (B3) diproses dengan penanganan khusus. Poin: +{poin}")

        # 3. UPDATE DATA (Simulasi Iterasi)
        st.session_state.total_poin += poin
        st.session_state.riwayat_sampah.append(f"{nama_item} ({jenis_sampah})")

    # --- TAMPILAN DASHBOARD ---
    st.divider()
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Total Poin Anda", f"{st.session_state.total_poin} XP")
    
    with col2:
        st.write("📜 **Riwayat Sampah:**")
        # Menggunakan FOR loop untuk menampilkan riwayat (Materi saat ini)
        if not st.session_state.riwayat_sampah:
            st.write("Belum ada sampah diproses.")
        else:
            for item in st.session_state.riwayat_sampah:
                st.text(f"- {item}")

else:
    # Tampilan jika sistem mati (Break)
    st.error("SISTEM TERKUNCI (SECURITY LOCKOUT)")
    if st.button("Reset Sistem (Admin Only)"):
        st.session_state.sistem_aktif = True
        st.session_state.total_poin = 0
        st.session_state.riwayat_sampah = []
        st.rerun()
