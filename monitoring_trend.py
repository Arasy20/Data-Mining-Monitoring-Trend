# Import library yang dibutuhkan
from pytrends.request import TrendReq
import matplotlib.pyplot as plt
import pandas as pd

# Fungsi utama untuk menjalankan tool
def monitor_google_trends():
    """
    Fungsi untuk meminta input dari user, mengambil data dari Google Trends,
    dan membuat visualisasi tren.
    """
    # Inisialisasi koneksi ke Google Trends
    # hl='id-ID' untuk hasil dalam Bahasa Indonesia, tz=420 untuk WIB (UTC+7)
    pytrends = TrendReq(hl='id-ID', tz=420)

    # --- Meminta Input dari User ---
    print("Selamat Datang di Tools Monitoring Google Trends!")
    
    # Meminta keyword
    input_keywords = input("Masukkan keyword yang ingin dicari (pisahkan dengan koma jika lebih dari satu): ")
    keyword_list = [keyword.strip() for keyword in input_keywords.split(',')]

    # Meminta periode waktu
    print("\nContoh format periode waktu: 'today 5-y' (5 tahun terakhir), 'today 12-m' (12 bulan terakhir), 'now 7-d' (7 hari terakhir)")
    timeframe = input("Masukkan periode waktu: ")

    # Meminta wilayah geografis
    print("\nContoh kode wilayah: 'ID' (Indonesia), 'US' (Amerika Serikat), biarkan kosong untuk Seluruh Dunia")
    geo = input("Masukkan kode wilayah (biarkan kosong jika ingin skala dunia): ").upper()

    # --- Mengambil Data ---
    print("\nSedang mengambil data dari Google Trends...")
    try:
        # Membangun payload (permintaan data) dengan parameter dari user
        pytrends.build_payload(kw_list=keyword_list, timeframe=timeframe, geo=geo)
        
        # Mengambil data "Interest Over Time"
        data_tren = pytrends.interest_over_time()

        if data_tren.empty:
            print("Tidak ada data ditemukan untuk keyword atau parameter yang Anda masukkan.")
            return

    except Exception as e:
        print(f"Terjadi error saat mengambil data: {e}")
        return

    # --- Membuat Visualisasi ---
    print("Membuat visualisasi grafik...")
    
    # Menghapus kolom 'isPartial' karena tidak dibutuhkan untuk grafik
    if 'isPartial' in data_tren.columns:
        data_tren = data_tren.drop(columns=['isPartial'])

    # Membuat plot/grafik
    plt.figure(figsize=(15, 7)) # Mengatur ukuran gambar grafik
    data_tren.plot(kind='line', ax=plt.gca()) # ax=plt.gca() agar plot dalam figure yang sama

    # Menambahkan judul dan label
    plt.title(f'Tren Minat Pencarian untuk: {", ".join(keyword_list)}', fontsize=16)
    plt.xlabel('Tanggal', fontsize=12)
    plt.ylabel('Indeks Minat Relatif (0-100)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(title='Keywords', fontsize=10)
    
    # Menyimpan grafik sebagai file gambar
    nama_file_gambar = 'grafik_tren.png'
    plt.savefig(nama_file_gambar)
    print(f"Grafik berhasil disimpan sebagai '{nama_file_gambar}'")

    # Menampilkan grafik
    plt.show()

# Menjalankan fungsi utama
if __name__ == "__main__":
    monitor_google_trends()