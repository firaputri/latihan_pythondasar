pricelist = {
    "ayam": 15000,
    "sapi": 12000,
    "babi": 10000
}

total_kotor = 0
total_diskon = 0

while True:
    jenis = input("Jenis daging (ayam/sapi/babi): ").lower()

    if jenis not in pricelist:
        print("Jenis daging tidak tersedia.")
        continue

    kg = float(input("Jumlah kilogram: "))
    subtotal = pricelist[jenis] * kg

    # Nested if
    if jenis == "ayam":
        if kg >= 5:
            diskon = subtotal * 0.10
        else:
            diskon = 0

    elif jenis == "sapi":
        if kg >= 2:
            diskon = subtotal * 0.15
        else:
            diskon = 0

    else:  # babi
        if kg >= 3:
            diskon = subtotal * 0.12
        else:
            diskon = 0

    total_kotor += subtotal
    total_diskon += diskon

    print("\n===== DETAIL TRANSAKSI =====")
    print("Subtotal    :", subtotal)
    print("Diskon      :", diskon)
    print("Total Bayar :", subtotal - diskon)

    # Tanya apakah ingin membeli lagi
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
            exit()

        else:
            print("Masukkan 'ya' atau 'cukup'.")