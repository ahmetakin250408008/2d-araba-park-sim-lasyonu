import pygame
import sys
# 3. SINIFIMIZ OLAN 'Engel'i de BURAYA EKLEDİK
from models import OyuncuArabasi, ParkAlani, Engel 

GENISLIK = 800
YUKSEKLIK = 600
ARKA_PLAN_RENK = (50, 50, 50) 

def oyun_dongusu():
    pygame.init()
    # Assets klasöründen görselleri yükleme (Gereksinim 7.a için)
    try:
        araba_resmi = pygame.image.load("assets/araba.png")
        zemin_resmi = pygame.image.load("assets/zemin.png")
    except:
        print("Bilgi: Görsel dosyaları bulunamadı, varsayılan çizimlere devam ediliyor.")
    ekran = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
    pygame.display.set_caption("2D Araba Park Simülasyonu")
    saat = pygame.time.Clock()

    araba = OyuncuArabasi(100, 300, 40, 80, (255, 0, 0))
    park_yeri = ParkAlani(600, 250, 60, 120)
    
    # ENGELLERİMİZİ OLUŞTURUYORUZ (3. Sınıf Kullanımı)
    engel_1 = Engel(300, 100, 20, 300) # Ortada dikey bir duvar
    engel_2 = Engel(500, 400, 200, 20) # Altta yatay bir duvar
    engeller_listesi = [engel_1, engel_2]

    calisiyor = True

    while calisiyor:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                calisiyor = False

        tuslar = pygame.key.get_pressed()
        
        # Hareket etmeden ÖNCEKİ konumumuzu kaydediyoruz (Duvara çarparsak buraya döneceğiz)
        eski_x = araba.get_x()
        eski_y = araba.get_y()

        if tuslar[pygame.K_LEFT]:
            araba.set_x(araba.get_x() - araba.max_hiz)
        if tuslar[pygame.K_RIGHT]:
            araba.set_x(araba.get_x() + araba.max_hiz)
        if tuslar[pygame.K_UP]:
            araba.set_y(araba.get_y() - araba.max_hiz)
        if tuslar[pygame.K_DOWN]:
            araba.set_y(araba.get_y() + araba.max_hiz)

        araba.ekran_sinirlarini_kontrol_et(GENISLIK, YUKSEKLIK)

        # ENGEL ÇARPIŞMA KONTROLÜ
        araba_rect = pygame.Rect(araba.get_x(), araba.get_y(), araba.genislik, araba.yukseklik)
        for engel in engeller_listesi:
            if araba_rect.colliderect(engel.rect):
                # Eğer çarparsak, eski konumumuza geri dönüyoruz (hareket iptal oluyor)
                araba.set_x(eski_x)
                araba.set_y(eski_y)

        if araba.park_alanina_girdi_mi(park_yeri.rect):
            park_yeri.renk = (255, 255, 0) 
        else:
            park_yeri.renk = (0, 255, 0)   

        ekran.fill(ARKA_PLAN_RENK)
        
        # Sahneleri Çizdiriyoruz
        park_yeri.ciz(ekran)
        for engel in engeller_listesi:
            engel.ciz(ekran)
        araba.ciz(ekran)
        
        pygame.display.flip()
        saat.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    try:
        oyun_dongusu()
    except Exception as e:
        print(f"Sistem Hatası: {e}")