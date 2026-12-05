#pgzero
import pgzrun

WIDTH = 1000 # Pencerenin genişliği
HEIGHT = 500 # Pencerenin yüksekliği
TITLE = "Zeynep ve Evcil Hayvanları" # Oyun penceresinin başlığı

ZEMIN = 470 # Karakterlerin ayaklarının bastığı yer

# Nesneler (anchor: resmin alt ortası zemine basar)
kiz = Actor('kiz', (80, ZEMIN), anchor=('center', 'bottom'))
kedicik = Actor('kedicik_sol', (880, ZEMIN), anchor=('center', 'bottom'))
tavsancik = Actor('tavsancik_sol', (950, ZEMIN), anchor=('center', 'bottom'))

# 1. seviye: dubalar (içinden geçilmez, üstünden zıpla)
dubalar = [Actor('duba', (350, ZEMIN), anchor=('center', 'bottom')),
           Actor('duba', (620, ZEMIN), anchor=('center', 'bottom'))]

# 2. seviye: dikenler (değersen başa dönersin)
dikenler = [Actor('diken', (300, ZEMIN), anchor=('center', 'bottom')),
            Actor('diken', (520, ZEMIN), anchor=('center', 'bottom')),
            Actor('diken', (740, ZEMIN), anchor=('center', 'bottom'))]

seviye = 1
havada = False   # Zeynep zıplıyor mu?
kazandi = False  # Oyun bitti mi?

def draw():
    screen.blit('backgroud', (0, 0))
    if seviye == 1:
        for duba in dubalar:
            duba.draw()
    else:
        for diken in dikenler:
            diken.draw()
    kedicik.draw()
    tavsancik.draw()
    kiz.draw()
    screen.draw.text("Seviye " + str(seviye), midtop=(500, 15), fontsize=40, color="purple")

    if kazandi:
        screen.draw.filled_rect(Rect(0, 0, WIDTH, HEIGHT), (142, 30, 162))
        screen.draw.text("KAZANDIN!", center=(500, 200), fontsize=100, color="white")
        screen.draw.text("Zeynep dostlarını kurtardı!", center=(500, 290), fontsize=40, color=(152, 232, 222))

# Zıplama: önce yukarı çıkar, sonra aşağı iner
def zipla():
    global havada
    havada = True
    animate(kiz, tween="decelerate", duration=0.35, y=ZEMIN - 110, on_finished=dus)

def dus():
    animate(kiz, tween="accelerate", duration=0.35, y=ZEMIN, on_finished=indi)

def indi():
    global havada
    havada = False

def on_key_down(key):
    if key == keys.SPACE and not havada:
        zipla()

def update(dt):
    global seviye, kazandi
    if kazandi:
        return

    # Kontroller
    eski_x = kiz.x
    if keyboard.left and kiz.x > 30:
        kiz.x = kiz.x - 5
        kiz.image = 'kiz_sol'
    elif keyboard.right:
        kiz.x = kiz.x + 5
        kiz.image = 'kiz'

    if seviye == 1:
        # Dubalar: yerdeyken içinden geçemezsin
        for duba in dubalar:
            if not havada and abs(kiz.x - duba.x) < 35:
                kiz.x = eski_x
    else:
        # Dikenler: yerdeyken değersen başa dönersin
        for diken in dikenler:
            if not havada and abs(kiz.x - diken.x) < 35:
                kiz.x = 80

    # Zeynep hayvanların yanına gelince
    if kiz.x > kedicik.x - 50:
        if seviye == 1:
            seviye = 2       # 2. seviyeye geç
            kiz.x = 80
        else:
            kazandi = True   # Kazanma ekranı

pgzrun.go() # Oyunu başlatır (en sonda kalmalı)
