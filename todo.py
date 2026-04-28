import json
import os

TASKS_FILE = 'tasks.json'

def load_tasks():
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_tasks(tasks):
    try:
        with open(TASKS_FILE, 'w') as f:
            json.dump(tasks, f, indent=4)
    except IOError as e:
        print(f"[!] Gagal menyimpan data: {e}")

def lihat_tugas(tasks):
    if not tasks:
        print("\n[!] Belum ada tugas di dalam daftar.")
    else:
        print("\n--- Daftar Tugas ---")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def tambah_tugas(tasks):
    task = input("\nMasukkan deskripsi tugas baru: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("[✓] Tugas berhasil ditambahkan!")
    else:
        print("[!] Deskripsi tugas tidak boleh kosong.")

def hapus_tugas(tasks):
    # PRD meminta menampilkan daftar secara otomatis saat ingin menghapus
    lihat_tugas(tasks)
    if not tasks:
        return

    try:
        input_nomor = input("\nMasukkan nomor tugas yang ingin dihapus (atau tekan Enter untuk batal): ").strip()
        if not input_nomor:
            return
            
        nomor = int(input_nomor)
        if 1 <= nomor <= len(tasks):
            removed_task = tasks.pop(nomor - 1)
            save_tasks(tasks)
            print(f"[✓] Tugas '{removed_task}' berhasil dihapus!")
        else:
            print(f"[!] Nomor tidak valid. Masukkan angka antara 1 sampai {len(tasks)}.")
    except ValueError:
        print("[!] Input tidak valid. Harap masukkan nomor berupa angka.")

def main():
    tasks = load_tasks()
    
    while True:
        print("\n=== MENU UTAMA TO-DO LIST ===")
        print("1. Tambah Tugas")
        print("2. Lihat Tugas")
        print("3. Hapus Tugas")
        print("4. Keluar")
        
        pilihan = input("Pilih menu (1-4): ").strip()
        
        if pilihan == '1':
            tambah_tugas(tasks)
        elif pilihan == '2':
            lihat_tugas(tasks)
        elif pilihan == '3':
            hapus_tugas(tasks)
        elif pilihan == '4':
            print("Terima kasih telah menggunakan aplikasi To-Do List. Sampai jumpa!")
            break
        else:
            print("[!] Pilihan tidak valid. Silakan pilih menu 1, 2, 3, atau 4.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nAplikasi dihentikan paksa. Sampai jumpa!")
