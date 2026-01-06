def solve_knapsack(capacity, items):
    # items adalah list of tuples: (nama, berat, nilai)
    n = len(items)
    
    # Membuat tabel DP (n+1 x capacity+1)
    # Baris merepresentasikan barang, Kolom merepresentasikan kapasitas dari 0 sampai max
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Membangun tabel DP
    for i in range(1, n + 1):
        item_name, weight, value = items[i-1]
        for w in range(capacity + 1):
            if weight <= w:
                # Pilih maksimal antara: (nilai barang ini + nilai sisa kapasitas) ATAU (nilai tanpa barang ini)
                dp[i][w] = max(value + dp[i-1][w-weight], dp[i-1][w])
            else:
                # Jika barang terlalu berat, pakai nilai dari baris sebelumnya
                dp[i][w] = dp[i-1][w]

    # Nilai Maksimum
    max_value = dp[n][capacity]

    # Mencari item mana saja yang terpilih (Backtracking)
    selected_items = []
    total_weight = 0
    w = capacity
    
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            # Berarti item ke-i diambil
            item_name, weight, value = items[i-1]
            selected_items.append(items[i-1])
            total_weight += weight
            w -= weight

    return max_value, total_weight, selected_items

# --- DATA KASUS ---
# Format: (Nama, Berat, Nilai)
data_barang = [
    ("Kalung Berlian", 2, 80),
    ("Mahkota Emas", 5, 150),
    ("Lukisan Kuno", 10, 50),
    ("Patung Perak", 5, 60),
    ("Koin Antik", 1, 30),
    ("Pedang Pusaka", 8, 90),
    ("Cawan Kristal", 3, 45),
    ("Peta Harta", 1, 70),
    ("Batu Ruby", 2, 85),
    ("Buku Mantra", 4, 40)
]

kapasitas_tas = 25

# Eksekusi
max_val, tot_weight, items_chosen = solve_knapsack(kapasitas_tas, data_barang)

# --- OUTPUT ---
print("=== HASIL 0/1 KNAPSACK (DYNAMIC PROGRAMMING) ===")
print(f"Kapasitas Tas : {kapasitas_tas} kg")
print(f"Total Nilai   : {max_val}")
print(f"Total Berat   : {tot_weight} kg")
print("\nDaftar Item Terpilih:")
for item in items_chosen:
    print(f"- {item[0]} (Berat: {item[1]}, Nilai: {item[2]})")