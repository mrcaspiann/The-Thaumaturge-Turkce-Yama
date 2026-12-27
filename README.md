# The Thaumaturge – Türkçe Yama

The Thaumaturge için Türkçe yama. Diyaloglar, menüler, görevler, günlük, mektuplar ve ipuçları Türkçe. Tek tıkla kurulum ve kaldırma.

**Hazırlayan:** [Mr. Caspian](https://steamcommunity.com/id/MrCaspian/) · **Steam rehberi:** [aç](https://steamcommunity.com/sharedfiles/filedetails/?id=3863766376)

## Yama Hakkında

Wiktor Szulski'nin 1905 Varşova'sındaki hikâyesini artık Türkçe yaşayın! Bu yama oyunun **İngilizce** metinlerinin yerine geçer ve oyunu baştan sona Türkçe yapar.

### Neler Türkçe?

- Ana menü, ayarlar ve öğreticiler
- Tüm diyaloglar, seçenekler ve ara sahne altyazıları
- Ana görevler, yan görevler ve günlük
- Yetenekler, salutorlar ve dövüş metinleri
- Gözlemler, çıkarımlar, eşyalar, mektuplar ve gazeteler
- Sokaktaki konuşmalar

### Özellikler

- ~25.000 benzersiz metin çevrildi.
- Çeviride oyunun özgün dili olan Lehçe metin de esas alındı.
- Türkçe karakterlerin hepsi doğru görünür: **ğ Ğ ı İ ş Ş**
- Oyunun kendi dosyalarını değiştirmez, yalnızca tek bir dosya ekler.
- Kayıt dosyalarına (save) dokunmaz, istediğiniz zaman kaldırılabilir.

*Not: Seslendirme değişmez. Karakter adları ile Yidişçe, Rusça ve Fransızca sözlerin çoğu özgün hâliyle bırakıldı.*

## İndirme

**[► Türkçe Yamayı İndir (GitHub)](https://github.com/mrcaspiann/The-Thaumaturge-Turkce-Yama/releases/latest)**

Açılan sayfada **Assets** kısmındaki **The-Thaumaturge-Turkce-Yama-v1.0.zip** dosyasına tıklayın (yaklaşık 2 MB).

Yama oyunun **Steam** sürümü için hazırlandı.

## Kurulum

1. Oyunu kapatın.
2. İndirdiğiniz zip dosyasını herhangi bir klasöre çıkarın.
3. **Kur.bat** dosyasına çift tıklayın. Oyun klasörü otomatik bulunur.
4. "Türkçe yama kuruldu!" yazısını görünce pencereyi kapatın.
5. Oyunda metin dili **English** olarak kalmalı (yama İngilizcenin yerine geçer).

**Oyun klasörü bulunamazsa:** Kur.bat klasörün yolunu sorar, yolu yapıştırın. (Steam > oyuna sağ tık > Yönet > Yerel dosyalara göz at)

*Kurulum, oyunun Content\Paks\~mods klasörüne Turkce_Yama_P.pak dosyasını ekler.*

## Kaldırma

**Kaldir.bat** dosyasını çalıştırın. Oyun orijinal hâline döner.

**Alternatif:** Oyun klasöründeki TheThaumaturge\Content\Paks\~mods\Turkce_Yama_P.pak dosyasını silin.

## Sık Sorulan Sorular

**Oyun hâlâ İngilizce.**  
Ayarlar > Oynanış kısmında metin dilinin English olduğunu kontrol edin.

**Oyun güncellendi, bazı yazılar İngilizce oldu.**  
Güncellemeyle yeni metin eklenmiş olabilir. Lütfen bildirin, yamayı güncelleyelim.

**Kur.bat hata veriyor.**  
Sağ tıklayıp "Yönetici olarak çalıştır" deneyin.

**Antivirüs uyarı veriyor.**  
Kur.bat kısa bir PowerShell betiğini çalıştırır, Not Defteri ile okuyabilirsiniz.

**Kayıtlarım silinir mi?**  
Hayır. Yama kayıt dosyalarına dokunmaz.

**Oyunun tamamı test edildi mi?**  
Hayır, her bölüm baştan sona denetlenmedi. Gördüğünüz hataları bildirin.

**Çeviri hatası buldum.**  
Steam rehberinin yorumlarına veya GitHub'da [Issues](https://github.com/mrcaspiann/The-Thaumaturge-Turkce-Yama/issues) bölümüne yazın. Ekran görüntüsü ve oyunun neresinde olduğunu eklerseniz çok yardımcı olur.

## Yamayı kaynaktan derlemek (geliştiriciler için)

Bu repo oyun dosyası ve İngilizce metin içermez. Yama, kendi oyununuzdaki `pakchunk0-Windows.pak` okunarak derlenir.

Gerekenler: Windows, Python 3.10+ ve herhangi bir oyununuzla gelen Oodle DLL dosyası (`oo2core_*_win64.dll` veya `oo2ext_*_win64.dll`).

```
py -I tools\derle.py "C:\...\steamapps\common\The Thaumaturge" "C:\...\oo2core_9_win64.dll"
```

Çıktı, bulunduğunuz klasördeki `Turkce_Yama_P.pak` dosyasıdır.

### Klasörler
- `ceviri/*.tsv`: çeviriler (`ad alanı<TAB>anahtar<TAB>Türkçe`), oyundaki her metin dosyası için bir tane.
- `STYLE.md`: çeviri üslup rehberi ve terimler.
- `tools/derle.py`: derleme. `tools/pak.py`, `tools/pakyaz.py`: `.pak` okuma ve yazma. `tools/locres.py`: `.locres` okuma ve yazma.
- `kurulum/`: `Kur.bat`, `Kaldir.bat`.

### Teknik notlar
- Oyun Unreal Engine 5 kullanır. Metinler `Content/Localization/<ad>/en/<ad>.locres` dosyalarındadır (sürüm 3).
- Yama yalnızca `en` dosyalarını içeren, sıkıştırılmamış bir v11 pak dosyasıdır. Adındaki `_P` eki, oyunun kendi dosyalarından önce yüklenmesini sağlar.
- `Gestures_database` bilerek dışarıda bırakıldı, çünkü içindeki sözcükler jest sisteminin anahtarlarıdır.
- **Yer tutucular olduğu gibi kalmalıdır:** `[FOCUS]`, `[HP]`, `{name}`, `<i>…</>`, `<dl>…</>`. Oyun bazı cümleleri parçalardan kurduğu için satır başı ve sonundaki boşluklar da korunmalıdır.

## Teşekkürler

Yamayı beğendiyseniz Steam rehberine **puan vermeyi** ve **favorilere eklemeyi** unutmayın.

**Diğer Türkçe yamalarım:**

- [Blacksad: Under the Skin](https://steamcommunity.com/sharedfiles/filedetails/?id=3847568894)
- [SteamWorld Quest](https://steamcommunity.com/sharedfiles/filedetails/?id=3862697489)
- [Mafia: Definitive Edition](https://steamcommunity.com/sharedfiles/filedetails/?id=3852054131)
- [Red Dead Redemption 2](https://steamcommunity.com/sharedfiles/filedetails/?id=3862503227)
- [Thronebreaker: The Witcher Tales](https://steamcommunity.com/sharedfiles/filedetails/?id=3864418139)

*Bu yama gayriresmî ve ücretsiz bir hayran çalışmasıdır. Fool's Theory / 11 bit studios ile bağlantısı yoktur. Bütün haklar sahiplerine aittir. Oyunun yasal bir kopyası gerekir.*
