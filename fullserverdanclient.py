import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 9999

def jalankan_server():
    """Fungsi untuk menjalankan logika Server"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Menunggu koneksi di {HOST}:{PORT}...")

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Terhubung dengan {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                
                pesan_masuk = data.decode()
                print(f"\n[SERVER TERIMA]: {pesan_masuk}")

                if pesan_masuk.lower() == "exit":
                    conn.sendall(b"Server: Sampai jumpa!")
                    break

                conn.sendall(f"Pesan '{pesan_masuk}' telah diterima".encode())

def jalankan_client():
    """Fungsi untuk menjalankan logika Client"""
    # Beri jeda sedikit agar server sempat menyala duluan
    time.sleep(1) 
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
            print("[CLIENT] Berhasil terhubung!")

            while True:
                pesan = input("Masukkan pesan ke server (atau 'exit'): ")
                s.sendall(pesan.encode())

                data = s.recv(1024)
                print(f"[CLIENT TERIMA BALASAN]: {data.decode()}")

                if pesan.lower() == "exit":
                    break
        except ConnectionRefusedError:
            print("[CLIENT] Gagal terhubung. Pastikan server sudah siap.")

if __name__ == "__main__":
    # Membuat thread untuk server
    thread_server = threading.Thread(target=jalankan_server, daemon=True)
    
    # Menjalankan thread server
    thread_server.start()

    # Menjalankan fungsi client di main thread
    jalankan_client()

    print("\n--- Program Selesai ---")