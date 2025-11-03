   # Döviz Çevirici Uygulaması

Bu Python uygulaması, kullanıcıların farklı döviz kurlarını hızlı bir şekilde çevirebilmelerini sağlar.  
API üzerinden güncel döviz kurları alınır ve kullanıcının girdiği miktara göre dönüşüm yapılır.

## Özellikler
- USD, EUR, TRY ve diğer dövizler arasında dönüşüm
- Kullanıcıdan döviz türü ve miktarı alır
- Güncel kurları API üzerinden çeker
- Basit ve anlaşılır terminal tabanlı arayüz

## Kurulum
1. Python 3.x yüklü olmalı
2. Gerekli kütüphaneyi yükleyin:
   ```bash
   pip install requests
3.config.json dosyasına API anahtarınızı girin:
```json
{
    "API_KEY": "BURAYA_API_KEY"
}
```
## Kullanım
  1. Uygulamayı çalıştırın: ``` python doviz_cevirici.py ```
  2. Döviz türlerini ve miktarlarını girin (TRY ,USD ,EUR ,KWD vb.)
     
---------------------------------------------------------------------------------------------------------
# Currency Converter Application

This Python application allows users to quickly convert between different currencies.  
It fetches the latest exchange rates via an API and calculates conversions based on the amount entered by the user.

## Features
- Convert between USD, EUR, TRY, and other currencies
- Takes input for currency types and amount from the user
- Fetches up-to-date exchange rates via API
- Simple and user-friendly terminal interface

## Installation
1. Make sure Python 3.x is installed
2. Install the required library:
```bash
pip install requests
```
3.config.json dosyasına API anahtarınızı girin:
```json
{
    "API_KEY": "BURAYA_API_KEY"
}

```
## Usage
1. Run the application: ``` python doviz_cevirici.py ```
2. Enter the currencies and the amount (TRY, USD, EUR, KWD, etc.)

