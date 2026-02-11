import time as t
from user import active_user
from commands import command

def interface():
    print("\n" + "="*40)
    print("       PYTHON OS v1.2.0       ")
    print("="*40)
    
    # Eğer diskte admin yoksa kurulum yap
    if active_user.username is None:
        print("\n[!] KURULUM: Sistemde yönetici bulunamadı.")
        new_name = input("Yönetici Adı: ")
        new_pass = input("Yönetici Şifresi: ")
        active_user.register(new_name, new_pass)
        t.sleep(1)

    # Giriş Paneli
    print("\n--- SİSTEME GİRİŞ ---")
    while not active_user.is_logged_in:
        u_name = input("Kullanıcı Adı: ")
        u_pass = input("Şifre: ")

        if active_user.login(u_name, u_pass):
            print(f"\n[OK] Giriş başarılı. Hoş geldin {active_user.username}!")
            t.sleep(1)
            break
        else:
            print("[X] Hata: Bilgiler yanlış.")

    command()

if __name__ == "__main__":
    interface()