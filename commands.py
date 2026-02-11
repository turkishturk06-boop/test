import os
import time as t
from user import active_user

def command():
    def clr():
        os.system("cls" if os.name == "nt" else "clear")

    userspace = "userspace"
    if not os.path.exists(userspace):
        os.makedirs(userspace)

    clr()
    print(f"Python OS Terminaline Hoş Geldin, {active_user.username}!")
    
    while True:
        cmd = input(f"\n{active_user.username}@PythonOS > ").strip().lower()

        # --- YAZI YAZDIRMA ---
        if cmd.startswith("text "):
            out = cmd.replace("text ", "")
            print(f"\nÇIKTI: {out}")
            input("\nDevam etmek için ENTER...")
            clr()

        # --- ÇIKIŞ ---
        elif cmd == "quit":
            clr()
            print("Sistem kapatılıyor...")
            break

        # --- DOSYA OLUŞTURMA ---
        elif cmd.startswith("nfile "):
            dosya = cmd.replace("nfile ", "")
            yol = os.path.join(userspace, dosya)
            open(yol, "w", encoding="utf-8").close()
            print(f"'{dosya}' oluşturuldu.")
            input("\nDevam etmek için ENTER...")
            clr()

        # --- DOSYA DÜZENLEME ---
        elif cmd.startswith("edit "):
            dosya = cmd.replace("edit ", "")
            yol = os.path.join(userspace, dosya)
            if os.path.exists(yol) and os.path.isfile(yol):
                print(f"\n--- {dosya} Düzenleniyor ---")
                yeni_icerik = input("Yeni içeriği yazın (Python kodu yazabilirsiniz): ")
                with open(yol, "w", encoding="utf-8") as f:
                    f.write(yeni_icerik)
                print("Dosya başarıyla kaydedildi.")
            else:
                print("Hata: Dosya bulunamadı.")
            input("\nDevam etmek için ENTER...")
            clr()

        # --- DOSYA ÇALIŞTIRMA (YENİ) ---
        elif cmd.startswith("run "):
            dosya = cmd.replace("run ", "")
            yol = os.path.join(userspace, dosya)
            if os.path.exists(yol) and os.path.isfile(yol):
                print(f"\n>>> '{dosya}' ÇALIŞTIRILIYOR <<<\n")
                with open(yol, "r", encoding="utf-8") as f:
                    kod = f.read()
                    try:
                        exec(kod) # Dosya içeriğini Python kodu olarak çalıştırır
                    except Exception as e:
                        print(f"Çalıştırma Hatası: {e}")
                print("\n>>> PROGRAM SONLANDI <<<")
            else:
                print("Hata: Çalıştırılacak dosya bulunamadı.")
            input("\nDevam etmek için ENTER...")
            clr()

        # --- DOSYA OKUMA ---
        elif cmd.startswith("read "):
            dosya = cmd.replace("read ", "")
            yol = os.path.join(userspace, dosya)
            if os.path.exists(yol) and os.path.isfile(yol):
                with open(yol, "r", encoding="utf-8") as f:
                    print(f"\n--- {dosya} İÇERİĞİ ---\n")
                    print(f.read())
            else:
                print("Hata: Dosya bulunamadı.")
            input("\nDevam etmek için ENTER...")
            clr()

        # --- LİSTELEME ---
        elif cmd == "list":
            icerik = os.listdir(userspace)
            print(f"\n--- {userspace} İÇERİĞİ ---")
            if icerik:
                for oge in icerik:
                    print(f"> {oge}")
            else:
                print("Klasör boş.")
            input("\nDevam etmek için ENTER...")
            clr()

        # --- YARDIM ---
        elif cmd == "help":
            print("""
            KOMUTLAR:
            ------------------------------------------
            text [mesaj] : Ekrana yazı yazdırır.
            nfile [ad]   : Yeni dosya oluşturur.
            edit [ad]    : Dosya içeriğini düzenler.
            run [ad]     : Dosyayı Python kodu olarak yürütür.
            read [ad]    : Dosya içeriğini görüntüler.
            list         : Dosyaları listeler.
            del [ad]     : Silme işlemi yapar.
            clr          : Ekranı temizler.
            quit         : Çıkış yapar.
            ------------------------------------------
            """)
            input("Geri dönmek için ENTER...")
            clr()

        elif cmd == "clr":
            clr()

        else:
            if cmd != "":
                print(f"Hata: '{cmd}' geçersiz.")