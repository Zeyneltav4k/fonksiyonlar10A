from colorama import Fore, Back,Style


ilksayi=int(input("ilk sayıyı giriniz"))
ikincisayi=int(input("ikinci sayıyı giriniz"))
def toplama(ilk,ikinci):
    global sonuc
    sonuc=ilk+ikinci
    return sonuc
def cikarma(ilk,ikinci):
    global sonuc1
    sonuc1=ilk-ikinci
    return sonuc1
def carpma(ilk,ikinci):
    global sonuc2
    sonuc2=ilk*ikinci
    return sonuc2
def bölme(ilk,ikinci):
    global sonuc3
    sonuc3=ilk/ikinci
    return sonuc3
islem=int(input("""
            YAPMAK İSTEDİGİNİZ İSLEMİ SEÇİNİZ
            
            1-TOPLAMA
            2-ÇIKARMA
            3-ÇARPMA
            4-BÖLME
            """))
if islem==1:
    print(toplama(ilksayi,ikincisayi))
    print(Back.GREEN,Fore.RED,Style.BRIGHT  + str(sonuc))
elif islem==2:
    print(cikarma(ilksayi,ikincisayi))
    print(Back.GREEN, Fore.RED,Style.BRIGHT  + str(sonuc1))

elif islem==3:
    print(carpma(ilksayi,ikincisayi))
    print(Back.GREEN,Fore.RED,Style.BRIGHT  + str(sonuc2))

elif islem==4:
    print(bölme(ilksayi,ikincisayi))
    print(Back.GREEN,Fore.RED,Style.BRIGHT + str(sonuc3))

else:
    print(Fore.RED+str("lütfen 1 ile 4 arasında bir sayı seçiniz"))
