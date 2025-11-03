from instagramUserInfo import username, password  # Kullanıcı bilgilerini içerir. (Contains user information.)
from selenium import webdriver
from selenium.webdriver.common.by import \
    By  # HTML içeriğininden ilgili elementleri aramak için. (To search for the relevant elements from the HTML content.)
from selenium.webdriver.common.keys import \
    Keys  # Klavyeden tuş basma işlemini gerçekleştirmek için (To perform a key press operation from the keyboard.)
from selenium.webdriver.support.ui import \
    WebDriverWait  # İlgili sayfaların yüklenmesi için akıllı beklemeyi ayarlar (Sets up smart waiting for the loading of relevant pages.)
from selenium.webdriver.support import \
    expected_conditions as EC  # Bekleme koşullarını (Örn: Elementin görünür olması, tıklanabilir olması) tanımlar. WebDriverWait ile belilenen süre sonucunda işlem gerçekleşmezse TimeoutException hatası verir. (Defines the waiting conditions (E.g.: Element visibility, clickability). Throws TimeoutException if the operation does not occur within the time specified by WebDriverWait.)
from selenium.webdriver.common.action_chains import \
    ActionChains  # pop-up'lardaki şimdi değil butonu için (For the "Not Now" button in pop-ups.)
import time  # sleep() fonksiyonu için. (For the sleep() function.)
import csv  # Çekilen veriyi bir .csv uzantılı dosyaya kaydetmek için. (To save the extracted data to a .csv file.)
import sys  # Programdan güvenli çıkış için (For safe program exit)


class Instagram:
    # --- 1. BAŞLATMA METODU --- (--- 1. INITIALIZATION METHOD ---)
    def __init__(self, _username, _password):

        # Tarayıcı dilini İngilizce yapma (Set browser language to English)
        self.browserProfile = webdriver.ChromeOptions()
        self.browserProfile.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US'})
        # NOT: Modern Selenium için Service objesi kullanılması önerilir. (NOTE: Using a Service object is recommended for modern Selenium.)
        self.browser = webdriver.Chrome(options=self.browserProfile)

        # Kullanıcı bilgilerini tanımlama (Define user credentials)
        self.username = _username
        self.password = _password
        self.followButtonName = "Follow"  # Dili ingilizceye çevirdiğimiz için (Because we set the language to English)
        self.followingButtonName = "Following"  # Takip kontrolü için (For follow status control)

        # Herhangi bir element bulunmazsa 5 saniye bekle. (NoSuchElementException hatalarını önler) (Wait 5 seconds if no element is found. (Prevents NoSuchElementException errors))
        self.browser.implicitly_wait(5)

        # --- 2. GİRİŞ METODLARI --- (--- 2. SIGN-IN METHODS ---)

    def Sign_In(self):
        self.browser.get("https://www.instagram.com/")
        time.sleep(3)

        # Kullanıcı adı ve şifreyi gir (Enter username and password)
        self.browser.find_element(By.NAME, "username").send_keys(self.username)
        # En son kullanıcı bilgilerini Keys.ENTER ile gönderir. (Finally sends user credentials with Keys.ENTER.)
        self.browser.find_element(By.NAME, "password").send_keys(self.password + Keys.ENTER)
        time.sleep(5)

        # Kullanıcı bilgileri girildikten sonra çıkan doğrulama kodu pop-up'ı için kullanıldı. (Used for the verification code pop-up that appears after user information is entered.)
        self.WaitUserAction("Please enter the verification code (Press Enter if none)")

        # ÇIKTI: Pop-up kontrol durumu (OUTPUT: Pop-up check status)
        print("Checking for post-login popups...")
        self.Close_Popups()  # Pop-up'ları kapatmak için kullanılacak fonksiyon. (The function to be used to close pop-ups.)
        time.sleep(5)

    def WaitUserAction(self, message):
        """Kullanıcının manuel işlem yapması için botu durdurur."""  # (Pauses the bot for the user to perform a manual action.)
        # KULLANICI GİRİŞİ: Doğrulama kodu istemi (USER INPUT: Verification code prompt)
        input(f"BOT Awaiting Input: {message}")
        time.sleep(5)

    # --- 3. POP-UP KAPATMA METODU --- (--- 3. POP-UP CLOSING METHOD ---)
    def Close_Popups(self):
        """ActionChains kullanarak pop-up'ları kapatmayı dener."""  # (Attempts to close pop-ups using ActionChains.)
        # ÇIKTI: Strateji bilgisi (OUTPUT: Strategy information)
        print("Applying aggressive closing strategy with ActionChains...")

        # NOT_NOW_XPATH: İngilizce arayüze uygun XPATH (XPATH suitable for English interface)
        NOT_NOW_XPATH = "//*[text()='Not Now']"

        for attempt in range(3):  # Birden fazla pop-up için 3 deneme (3 attempts for multiple pop-ups)
            closed = False
            try:
                # Pop-up konteynerini bulma (Finding the pop-up container)
                dialog = WebDriverWait(self.browser, 5).until(
                    EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']")))
                notNow_btn = WebDriverWait(dialog, 5).until(EC.element_to_be_clickable((By.XPATH, NOT_NOW_XPATH)))

                # Şimdi Değil butonunu bulduktan sonra ActionChains ile tıklama (Clicking with ActionChains after finding the Not Now button)
                ActionChains(self.browser).move_to_element(notNow_btn).click(notNow_btn).perform()

                # ÇIKTI: Başarılı deneme durumu (OUTPUT: Successful attempt status)
                print(f"Popup closed with ActionChains on attempt {attempt + 1}.")
                time.sleep(2)
                closed = True  # Pop-up kapatıldı bilgisini taşır (Carries the information that the pop-up is closed)
            except:
                pass

            # Pop-up kapatıldıysa döngüden çık (Exit the loop if the pop-up is closed)
            if not closed:
                break  # Kapatılacak bir şey kalmadı (Nothing left to close)

        # ÇIKTI: Nihai pop-up durumu (OUTPUT: Final pop-up status)
        if not closed and attempt == 2:
            print("Please check popups manually.")
        else:
            print("All visible popups handled.")

    # --- 4. TAKİPÇİ ÇEKME METODU (Ana İşlev) --- (--- 4. FOLLOWER SCRAPING METHOD (Main Function) ---)
    def Get_Followers(self):
        """Takipçi listesini kaydırarak çeker ve listeyi döndürür."""  # (Scrapes the follower list by scrolling and returns the list.)
        # Instagram profil sayfasına gitme (Go to Instagram profile page)
        self.browser.get(f"https://www.instagram.com/{self.username}/")
        time.sleep(4)

        followers_list = []  # Takipçi listesini barındıracak liste (List to contain the follower list)

        # Takipçiler butonunu bul ve tıkla (Find and click the Followers button)
        followers_btn = WebDriverWait(self.browser, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/followers/')]"))
        )
        followers_btn.click()
        time.sleep(3)

        # Takipçi popup'ını bekle (Wait for the follower popup)
        dialog = WebDriverWait(self.browser, 15).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']"))
        )

        # Kaydırılabilir alanı (scroll) bulmak için XPath (XPath to find the scrollable area)
        try:
            scroll_area = WebDriverWait(self.browser, 10).until(
                EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[@tabindex='0']"))
            )
        except:
            # ÇIKTI: Kaydırma alanı hatası (OUTPUT: Scroll area error)
            print("Scroll area not found. Using general dialog area.")
            scroll_area = dialog

        # DİNAMİK SCROLL DÖNGÜSÜ (Büyük Listeler İçin) (DYNAMIC SCROLL LOOP (For Large Lists))
        last_count = 0
        scroll_attempts = 0  # Döngü için gerekli kontrol değişkeni (Control variable required for the loop)
        MAX_SCROLL_ATTEMPTS = 3  # Başarısız deneme sınırı (Failure attempt limit)
        MAX_WAIT_TIME = 5  # Her denemede 5 saniye bekleme (5 seconds wait for each attempt)

        # ÇIKTI: Yüklenme durumu (OUTPUT: Loading status)
        print("Follower list is loading...")

        while scroll_attempts < MAX_SCROLL_ATTEMPTS:

            current_elements = dialog.find_elements(By.XPATH, ".//a")
            last_count = len(
                current_elements)  # Son kaydırma işlemi öncesi toplam takipçi sayısı (Total follower count before the last scroll operation)

            # Kaydırma İşlemi (Scrolling Operation)
            self.browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scroll_area)
            time.sleep(MAX_WAIT_TIME)  # Listeyi yüklemesi için 5 saniye bekle (Wait 5 seconds for the list to load)

            new_elements = dialog.find_elements(By.XPATH, ".//a")
            current_count = len(
                new_elements)  # Kaydırma sonrası bulunana link/takipçi sayısı (Link/follower count found after scrolling)

            # Durma Koşulu Kontrolü (Stop Condition Check)
            if current_count == last_count:
                scroll_attempts += 1
                # ÇIKTI: Başarısız deneme (OUTPUT: Failed attempt)
                print(f"[{scroll_attempts}. Failed Attempt] No new data. Total links: {current_count}")

            else:
                # ÇIKTI: Yeni veri yüklendi (OUTPUT: New data loaded)
                print(f"NEW DATA LOADED. Total links: {current_count}")
                scroll_attempts = 0  # Yeni eleman bulundu, sayacı sıfırla (New element found, reset the counter)

        # ÇIKTI: Döngü tamamlandı (OUTPUT: Loop completed)
        print(f"Scrolling loop completed.")

        # VERİ ÇEKME VE FİLTRELEME (DATA EXTRACTION AND FILTERING)
        final_elements = dialog.find_elements(By.XPATH, ".//a")

        for element in final_elements:
            username_text = element.text.strip()

            # Metin filtrelemesi yaparak sadece kullanıcı adlarını listeye ekler (Filters text to add only usernames to the list)
            # username_text boşluk içermemeli, 2 karakterden fazla olmalı ve ing/tr filtre kelimeleri olmamalı (username_text should not contain spaces, be longer than 2 characters, and should not contain tr/en filter words)
            if username_text and ' ' not in username_text and len(username_text) > 2 and username_text.lower() not in (
                    "takip", "et", "kaldır", "onayla", "tavsiye", "follow", "unfollow", "cancel", "confirm",
                    "suggested"):
                # Kullanıcı ismini followers_list'e ekleme (Adding the username to the followers_list)
                if username_text not in followers_list:
                    followers_list.append(username_text)

        # ÇIKTI: Toplam takipçi sayısı (OUTPUT: Total follower count)
        print(f"\nTotal {len(followers_list)} unique followers found.")
        return followers_list  # Listeyi döndür (Return the list)

    # --- 5. TAKİPÇİ KAYDETME METODU --- (--- 5. FOLLOWER SAVING METHOD ---)
    def Save_To_CSV(self, data_list, filename="followers.csv"):
        """Çekilen takipçi listesini CSV dosyasına kaydeder."""  # (Saves the scraped follower list to a CSV file.)
        if not data_list:
            # ÇIKTI: Kaydedilecek veri yok (OUTPUT: No data to save)
            print("No followers found to save.")
            return

        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Username'])  # Başlık satırı (Header row)
            for username_item in data_list:
                writer.writerow([username_item])
        # ÇIKTI: Kayıt başarılı (OUTPUT: Save successful)
        print(f"Follower list saved to {filename}.")

    def Quit_Browser(self):
        if self.browser:
            self.browser.quit()
            # ÇIKTI: Tarayıcı kapatıldı (OUTPUT: Browser closed)
            print("Browser closed safely.")

    # --- 6. KULLANICI TAKİP METODU --- (--- 6. FOLLOW USER METHOD ---)
    def Follow_User(self, _username):  # NOT: Metot adı Follow_User olmalı (NOTE: Method name should be Follow_User)
        self.browser.get(f"https://www.instagram.com/{_username}/")
        time.sleep(2)

        try:
            # Buton 2 div bloğu arasında olduğu için contains(., 'İlgili buton ismi') ile bulduk (We found the button using contains(., 'Relevant button name') because it is between 2 div blocks.)
            follow_button = self.browser.find_element(By.XPATH,
                                                      f"//button[contains(., '{self.followButtonName}') or contains(., '{self.followingButtonName}')]")

            # Mantık: Takip et butonu görüyorsak (Follow), tıkla. Diğer türlü zaten takip ediyorsundur. (Logic: If we see the follow button, click it. Otherwise, you are already following.)
            if follow_button.text == self.followButtonName:
                follow_button.click()
                # ÇIKTI: Takip başarılı (OUTPUT: Follow successful)
                print(f"Successfully followed {_username}.")
                time.sleep(2)
            else:
                # ÇIKTI: Zaten takip ediliyor (OUTPUT: Already following)
                print(_username + ' is already being followed.')
        except:
            # ÇIKTI: Buton bulunamadı hatası (OUTPUT: Button not found error)
            print(f"\n! Could not find Follow/Following button for {_username}")

    # --- 7. KULLANICI TAKİP BIRAKMA METODU --- (--- 7. UNFOLLOW USER METHOD ---)
    def UnFollow_User(self, _username):  # NOT: Metot adı UnFollow_User olmalı (NOTE: Method name should be UnFollow_User)
        self.browser.get(f"https://www.instagram.com/{_username}/")
        time.sleep(2)

        try:
            # Takip/Takip Ediliyor butonunu bul (Find the Follow/Following button)
            follow_button = self.browser.find_element(By.XPATH,
                                                      f"//button[contains(., '{self.followingButtonName}') or contains(., '{self.followButtonName}')]")

            # Mantık: Takip ediliyor butonu görüyorsak (Following/Takiptesin), tıkla. (Logic: If we see the Following button, click it.)
            if follow_button.text == self.followingButtonName or follow_button.text == "Takiptesin":
                follow_button.click()
                time.sleep(5)
                # Takip bırakma onay tuşuna basıldı (İngilizce XPATH kullanıldı) (Unfollow confirmation button was clicked (English XPATH used))
                self.browser.find_element(By.XPATH, '/html/body/div[4]/div[2]/div/div/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div/div[8]/div[1]/div/div/div[2]/div/div/span/span').click()
                # ÇIKTI: Takip bırakma başarılı (OUTPUT: Unfollow successful)
                print(f"Successfully unfollowed {_username}.")
            else:
                # ÇIKTI: Zaten takip edilmiyor (OUTPUT: Not followed)
                print(_username + ' is not currently followed.')
        except:
            # ÇIKTI: Buton bulunamadı hatası (OUTPUT: Button not found error)
            print(f"\n! Could not find Unfollow/Following button for {_username}")

    def Menu(self):
        print("\n╭────────────────────────────────────╮")
        print("│   ⚙️ MAIN OPERATIONS MENU          │")  # (MAIN OPERATIONS MENU)
        print("╰────────────────────────────────────╯")
        # MENÜ SEÇENEKLERİ (İngilizce) (MENU OPTIONS (English))
        print(" ├─ [ 1 ] Get User Followers Data")
        print(" ├─ [ 2 ] Follow an Account")
        print(" ├─ [ 3 ] Unfollow an Account")
        print(" ╰─ [ 0 ] Exit Program Safely")
        print("\n")


# --- KULLANIM KISMI --- (--- USAGE PART ---)
instagram = Instagram(username, password)
instagram.Sign_In()

instagram.Menu()
# KULLANICI GİRİŞİ (USER INPUT)
userChoice = input("Your choice ->").strip()

while True:
    if userChoice == '1':
        followers = instagram.Get_Followers()
        instagram.Save_To_CSV(followers)
        time.sleep(3)
        instagram.Menu()
        userChoice = input("Your choice ->").strip()

    elif userChoice == '2':
        # KULLANICI GİRİŞİ: Takip edilecek hesap adı (USER INPUT: Username to follow)
        user = input("Username of the account to follow ->").strip()
        instagram.Follow_User(user)
        time.sleep(3)
        instagram.Menu()
        userChoice = input("Your choice ->").strip()

    elif userChoice == '3':
        # KULLANICI GİRİŞİ: Takibi bırakılacak hesap adı (USER INPUT: Username to unfollow)
        user = input("Username of the account to unfollow ->").strip()
        instagram.UnFollow_User(user)
        time.sleep(3)
        instagram.Menu()
        userChoice = input("Your choice ->").strip()

    elif userChoice == '0':
        instagram.Quit_Browser()
        sys.exit()
        break

    else:
        # ÇIKTI: Hatalı seçim uyarısı (OUTPUT: Invalid selection warning)
        print("You made an invalid selection. Please choose a number from the options! \n")
        time.sleep(1)
        instagram.Menu()
        userChoice = input("Your choice ->").strip()