import mysql.connector
import os

# Konfigurasi Database
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="game_db"
    )

def ambil_data_pemain(username):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM players WHERE username = %s", (username,))
    player = cursor.fetchone()
    conn.close()
    return player

def update_diamond_db(username, jumlah):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE players SET diamond = diamond + %s WHERE username = %s", (jumlah, username))
    conn.commit()
    conn.close()

# --- SIMULASI MENU TOPUP ---
user_login = "Player1"
player_data = ambil_data_pemain(user_login)

print(f"Halo {player_data['username']}! Saldo saat ini: {player_data['diamond']} 💎")
print("1. Topup 50 Diamond (QRIS)")
pilihan = input("Pilih: ")

if pilihan == "1":
    # Menampilkan QRIS (pastikan ada file qris.png di folder)
    if os.path.exists("qris.png"):
        os.startfile("qris.png")
    
    konfirmasi = input("Ketik 'BAYAR' jika sudah transfer: ")
    if konfirmasi.upper() == "BAYAR":
        update_diamond_db(user_login, 50)
        print("✅ Diamond berhasil ditambahkan ke database!")
        
        # Cek saldo terbaru
        player_baru = ambil_data_pemain(user_login)
        print(f"Saldo baru anda: {player_baru['diamond']} 💎")