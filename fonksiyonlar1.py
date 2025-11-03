def yazdirma(yazi):
    print(yazi)
#isim=input("isminizi giriniz")
#yazdirma(isim)
def usbul(taban,us):
    global sonuc
    sonuc=taban**us
    return sonuc

taban=int(input("tabanı giriniz"))
us=int(input("üssü giriniz"))

usbul(taban,us)

print(f"{taban} nin {us} kuvveti {sonuc} dir")
print(pow(2,5))