import requests
import json

    #Json dosyasından api anahtarını okuma:
with open("config.json","r") as file:
    config = json.load(file)

api_key = config["API_KEY"]
api_url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/" #en sondaki hangi döviz kurundan çevi yapacağını gösteriyor
bozulan_doviz = input("Bozulan döviz türü: ").upper() #USD
alinan_doviz = input("Alınan döviz türü: ").upper() #TRY

while True:
    try:
        miktar = int(input(f"Ne kadar {bozulan_doviz} bozdurmak istiyorsunuz: "))
    except ValueError as e:
        print("Bir tam sayı giriniz!")
    else:
        break

    #Veri Çekme:
#Bağlantı kontrolü
url_sonuc = requests.get(api_url + bozulan_doviz) #url'deki eksik para birimi kısmı tamamlandı
if url_sonuc.status_code != 200:
    raise ConnectionError("API'ye bağlanılamadı! İnternet bağlantınızı veya API anahtarını kontrol edin.")

#Döviz kodu kontrolü
url_sonuc_json = json.loads(url_sonuc.text)
if alinan_doviz not in url_sonuc_json["conversion_rates"]:
    raise ValueError("Geçersiz döviz kodu girdiniz {}1".format(alinan_doviz))

# print(url_sonuc_json["conversion_rates"][alinan_doviz]) #USD ile 1 doların kaç TL ettiğini yazdırır.
print("\n")
print("1{0} = {1} {2}".format(bozulan_doviz,url_sonuc_json["conversion_rates"][alinan_doviz],alinan_doviz))
print("{0} {1} = {2} {3}".format(miktar,bozulan_doviz,(miktar * url_sonuc_json["conversion_rates"][alinan_doviz]),alinan_doviz))
