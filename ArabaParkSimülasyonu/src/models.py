import pygame

class Arac:
    def __init__(self, x, y, genislik, yukseklik, renk):
        self.__x = x
        self.__y = y
        self.genislik = genislik
        self.yukseklik = yukseklik
        self.renk = renk
        self.hiz = 0

    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    def set_x(self, yeni_x):
        self.__x = yeni_x

    def set_y(self, yeni_y):
        self.__y = yeni_y

    def ciz(self, ekran):
        pygame.draw.rect(ekran, self.renk, (self.__x, self.__y, self.genislik, self.yukseklik))


class OyuncuArabasi(Arac):
    def __init__(self, x, y, genislik, yukseklik, renk):
        super().__init__(x, y, genislik, yukseklik, renk)
        self.donus_acisi = 0
        self.max_hiz = 5

    def ciz(self, ekran):
        super().ciz(ekran)
        pygame.draw.rect(ekran, (0, 0, 0), (self.get_x() + 5, self.get_y() + 5, self.genislik - 10, 10))
        
    def ekran_sinirlarini_kontrol_et(self, ekran_genislik, ekran_yukseklik):
        # Ekranın dışına çıkmasını engelleme mantığı
        if self.get_x() < 0:
            self.set_x(0)
        elif self.get_x() + self.genislik > ekran_genislik:
            self.set_x(ekran_genislik - self.genislik)
            
        if self.get_y() < 0:
            self.set_y(0)
        elif self.get_y() + self.yukseklik > ekran_yukseklik:
            self.set_y(ekran_yukseklik - self.yukseklik)
            
    def park_alanina_girdi_mi(self, park_alani_rect):
        araba_rect = pygame.Rect(self.get_x(), self.get_y(), self.genislik, self.yukseklik)
        return araba_rect.colliderect(park_alani_rect)


class ParkAlani:
    def __init__(self, x, y, genislik, yukseklik):
        self.rect = pygame.Rect(x, y, genislik, yukseklik)
        self.renk = (0, 255, 0)
        self.dolu_mu = False

    def ciz(self, ekran):
        pygame.draw.rect(ekran, self.renk, self.rect, 3) 
class Engel:
    def __init__(self, x, y, genislik, yukseklik):
        self.rect = pygame.Rect(x, y, genislik, yukseklik)
        self.renk = (100, 100, 100) # Gri renkli duvar

    def ciz(self, ekran):
        pygame.draw.rect(ekran, self.renk, self.rect)