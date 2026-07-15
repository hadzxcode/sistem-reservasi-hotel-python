''' SISTEM RESERVASI HOTEL '''

# ================== BAGIAN INPUT =================

label_data_nama_customer = 'nama customer'.ljust(50)
label_data_tanggal_lahir_customer = 'tanggal lahir customer (format : 18/08/1945)'.ljust(50)
label_data_tipe_kamar = 'tipe kamar (standard/deluxe/suite)'.ljust(50)
label_data_lama_waktu_penginapan = 'lama waktu menginap / hari'.ljust(50)
label_data_status_member = 'Status Member (gold/silver/non-member)'.ljust(50)


data_nama_customer = input(f'{label_data_nama_customer}: ').upper()
data_tanggal_lahir_customer = input(f'{label_data_tanggal_lahir_customer}: ')
data_tipe_kamar = input(f'{label_data_tipe_kamar}: ').lower()
data_lama_waktu_penginapan = int(input(f'{label_data_lama_waktu_penginapan}: '))
data_status_member = input(f'{label_data_status_member}: ').lower()



# =========== STATEMENT / LOGIC ==========================

# --- hitung umur customer
import datetime

tanggal_hari_ini = datetime.date.today()
split_tanggal_lahir_customer = data_tanggal_lahir_customer.split('/')

tanggal_lahir = int(split_tanggal_lahir_customer[0])
bulan_lahir = int(split_tanggal_lahir_customer[1])
tahun_lahir = int(split_tanggal_lahir_customer[2])

tanggal_lahir_customer = datetime.date(tahun_lahir,bulan_lahir,tanggal_lahir)

umur_hari = tanggal_hari_ini - tanggal_lahir_customer
umur_tahun = umur_hari.days // 365

# --- aturan harga
if data_tipe_kamar == 'standard' :
    harga_per_malam = 500000
elif data_tipe_kamar == 'deluxe' :
    harga_per_malam = 1000000
elif data_tipe_kamar == 'suite' :
    harga_per_malam = 2000000
else :
    harga_per_malam = 0

total_biaya_kamar = harga_per_malam * data_lama_waktu_penginapan

# --- Segmentasi pelanggan & diskon

if umur_tahun < 18 :
    kategori = 'Bawah Umur (Wajib Pendamping)'
    diskon = 0
elif umur_tahun >= 60 and data_status_member == 'gold' :
    kategori = 'Prioritas VVIP'
    diskon = 0.25
elif umur_tahun >= 18 and data_status_member == 'gold' and data_lama_waktu_penginapan >= 3 :
    kategori = 'Loyal Gold'
    diskon = 0.20
elif umur_tahun >= 18 and data_status_member == 'silver' :
    kategori = 'Reguler Silver'
    diskon = 0.10
else:
    kategori = 'Tamu Umum'
    diskon = 0

# --- Kalkulasi Keuangan (Aritmatika)

nominal_diskon = total_biaya_kamar * diskon
subtotal = total_biaya_kamar - nominal_diskon
pajak_daerah = subtotal * 0.10
total_tagihan = subtotal + pajak_daerah

# ---- OUTPUT

label_nama_tamu = 'Nama Tamu'.ljust(20)
label_umur_tamu = 'Umur'.ljust(20)
label_kategori_sistem = 'Kategori'.ljust(20)
label_tipe_kamar = 'Tipe Kamar'.ljust(20)
label_lama_menginap = 'Lama Menginap'.ljust(20)
label_harga_per_malam = 'Harga Permalam'.ljust(20)
label_total_biaya_kamar = 'Biaya Kamar'.ljust(20)
label_diskon = 'Diskon'.ljust(20)
label_subtotal = 'Subtotal'.ljust(20)
label_pajak_daerah = 'Pajak Daerah'.ljust(20)
label_total_tagihan = 'Total Tagihan'.ljust(20)

print(f'''
      
========================================
SISTEM RESERVASI HOTEL
========================================
{label_nama_tamu}: {data_nama_customer}
{label_umur_tamu}: {umur_tahun} tahun
{label_kategori_sistem }: {kategori}
----------------------------------------
{label_tipe_kamar}: {data_tipe_kamar}
{label_lama_menginap}: {data_lama_waktu_penginapan} hari
{label_harga_per_malam}: {harga_per_malam:,.2f}
{label_total_biaya_kamar}: {total_biaya_kamar:,.2f}
-----------------------------------------
{label_diskon}: {nominal_diskon:,.2f} dalam persen {diskon:.0%}
{label_subtotal}: {subtotal:,.2f} 
{label_pajak_daerah}: {pajak_daerah:,.2f}
-----------------------------------------
{label_total_tagihan}: {total_tagihan:,.2f}
      
      ''')

 