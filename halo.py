import json

# Fungsi untuk membaca file JSON
def muat_data_menu():
    with open("menu.json", "r") as file:
        return json.load(file)


# Fungsi 1 : Menampilkan menu ke layar
def tampilkan_menu(pricelist):
    print("\n===== DAFTAR HARGA DAGING =====")
    for nama, harga in pricelist["Jenis Daging"].items():
        print(f"{nama.capitalize()} : Rp{harga}/kg")
    print()


# Fungsi 2 : Menghitung diskon dengan Nested IF
def hitung_diskon(jenis, kg, subtotal):

    diskon = 0

    if jenis == "ayam":
        if kg >= 5:
            diskon = subtotal * 0.10

    elif jenis == "sapi":
        if kg >= 2:
            diskon = subtotal * 0.15

    elif jenis == "babi":
        if kg >= 3:
            diskon = subtotal * 0.12

    return diskon


# Fungsi 3 : Program Utama Kasir
def kasir():

    pricelist = muat_data_menu()

    total_kotor = 0
    total_diskon = 0

    while True:

        tampilkan_menu(pricelist)

        jenis = input("\nJenis daging (ayam/sapi/babi): ").lower()

        # PERBAIKAN 1
        if jenis not in pricelist["Jenis Daging"]:
            print("Jenis daging tidak tersedia.\n")
            continue

        kg = float(input("Jumlah kilogram: "))

        # PERBAIKAN 2
        subtotal = pricelist["Jenis Daging"][jenis] * kg

        diskon = hitung_diskon(jenis, kg, subtotal)

        total_kotor += subtotal
        total_diskon += diskon

        print("\n===== DETAIL TRANSAKSI =====")
        print("Subtotal    :", subtotal)
        print("Diskon      :", diskon)
        print("Total Bayar :", subtotal - diskon)

        while True:

            lagi = input("\nMau beli lagi? (ya/cukup): ").lower()

            if lagi == "ya":
                break

            elif lagi == "cukup":

                total_bayar = total_kotor - total_diskon

                print("\n===== STRUK PEMBELIAN =====")
                print("Total Kotor  :", total_kotor)
                print("Total Diskon :", total_diskon)
                print("Total Bayar  :", total_bayar)

                return

            else:
                print("Masukkan 'ya' atau 'cukup'.")


# Menjalankan Program
kasir()