# ai.py

# ====================================================
# JARINGAN OTAK AI (Bobot & Ambang Batas)
# Angka ini yang menentukan cara AI mengambil keputusan
# ====================================================
BOBOT_TINGGI = 0.5
BOBOT_UMUR = 2.0
AMBANG_BATAS = 100

print("🧠 ============================================= 🧠")
print("        SELAMAT DATANG DI OTAK AI MATEMATIKA       ")
print("  AI akan menentukan kelayakan masuk wahana ekstrim ")
print("🧠 ============================================= 🧠")

# Looping biar AI bisa ditanya terus-menerus
while True:
    print("\n------------------------------------------------")
    
    try:
        # 1. MENERIMA DATA (Input)
        tinggi = float(input("Masukkan Tinggi Badan (cm) : "))
        umur = float(input("Masukkan Umur (Tahun)      : "))
        
        # 2. PROSES BERPIKIR (Matematika Jaringan Saraf)
        # Rumus: (Input 1 x Bobot 1) + (Input 2 x Bobot 2)
        total_skor = (tinggi * BOBOT_TINGGI) + (umur * BOBOT_UMUR)
        
        # 3. MENAMPILKAN CARA BERPIKIR AI
        print("\n🤖 AI sedang memproses di jaringan otaknya...")
        print(f"   Rumus Saraf: ({tinggi} x {BOBOT_TINGGI}) + ({umur} x {BOBOT_UMUR}) = {total_skor}")
        
        # 4. KEPUTUSAN (Output)
        if total_skor >= AMBANG_BATAS:
            print("🎉 KEPUTUSAN AI: BOLEH MASUK WAHANA!")
        else:
            print("❌ KEPUTUSAN AI: TIDAK BOLEH MASUK!")
            
    except ValueError:
        print("Aduh! Masukinnya angka aja ya, jangan huruf.")

    # Tanya user mau lanjut mainan sama AI-nya atau udahan
    tanya = input("\nMau coba angka lain? (y/n): ").lower()
    if tanya != 'y':
        print("\n🧠 Otak AI dinonaktifkan. Sampai jumpa! 💤")
        break
