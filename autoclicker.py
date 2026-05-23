import threading
import time
import keyboard
import pyautogui

clicking = False  # Başlangıçta tıklama kapalı

def clicker():
    while True:
        if clicking:
            pyautogui.click()
        else:
            time.sleep(0.01)  # CPU'yu boşuna yormamak için küçük bekleme

# Tıklamayı ayrı thread'de çalıştır
thread = threading.Thread(target=clicker)
thread.daemon = True
thread.start()

print("F5 = Başlat, F6 = Durdur, ESC = Çıkış")

while True:
    if keyboard.is_pressed("f5"):
        clicking = True
        print("Clicker Başladı!")
        time.sleep(0.3)  # tuş tekrarına karşı küçük bekleme
    elif keyboard.is_pressed("f6"):
        clicking = False
        print("Clicker Durduruldu!")
        time.sleep(0.3)
    elif keyboard.is_pressed("esc"):
        print("Program kapatılıyor...")
        break
input("Çıkmak için Enter'a bas...")
