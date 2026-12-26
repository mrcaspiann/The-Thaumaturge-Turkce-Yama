# The Thaumaturge – Türkçe çeviri kılavuzu

## 1. Oyun
1905, Rus işgali altındaki Varşova. Oyuncu **Wiktor Szulski**: kibirli, zeki, alaycı ama vicdanlı bir taumaturg (erkek).
İnsanların **Kusurlarını** (Flaw) sezer, bu kusurlara tutunan **salutorları** (iblisleri) kendine bağlar.
Kız kardeşi (ikizi) **Ligia**, ölen babası Stanisław, çocukluk arkadaşı **Abaurycy** (kabadayı), **Rasputin**.
Dönem dili: 20. yüzyıl başı. Doğal, akıcı, hafif eski tınılı Türkiye Türkçesi; ağdalı değil.

## 2. Girdi / çıktı
Girdi satırı: `ID<TAB>işaret<TAB>İngilizce<TAB>Lehçe`. `@` ile başlayan satır bağlamdır (dosya / sahne adı).
- Lehçe metin oyunun ORİJİNALİDİR. Anlam, **sen/siz** (ty = sen; Pan/Pani/wy = siz) ve kişinin **cinsiyeti** için ona bak.
  İki metin çelişirse Lehçeye güven. Lehçe boş olabilir.
- İşaret `S` = oyuncunun diyalog SEÇENEĞİ. "Say you're innocent." gibi yönergeler sen'li emir olur: "Masum olduğunu söyle."
  "Ask…" = "…sor", "Admit…" = "…itiraf et", "Lie…" = "Yalan söyle: …". `S` ama doğrudan söz ise söz gibi çevir.
- UI/Gameplay satırlarında işaret yerinde anahtar adı bulunur; bağlam için kullan.
Çıktı satırı: `ID<TAB>Türkçe`. Başka sütun yok.

## 3. Biçim
- `<tag> <dl> <i> <b> <ru> <fr> <yd> <sp> <la> <ar> <br> </> <Tag_Neg>` etiketleri aynı sayıda kalır; konumu Türkçe söz dizimine göre kayabilir.
- `<dl>…</>`: Varşova sokak argosu. İçini Türkçe argo/halk ağzıyla karşıla, etiketi koru.
- `<ru> <yd> <fr> <sp> <la> <ar>` içindeki yabancı sözler ÇEVRİLMEZ, aynen kalır.
- `[FOCUS] [HP] [DAMAGE] [MIND] [GameplayEffect…] [Status…]` ve `{name}` aynen kalır. Bunlar simge/sayı/ad olur; ek gerekiyorsa cümleyi
  eke ihtiyaç kalmayacak biçimde kur ("[HP] değerini 5 artırır"). `[signature]` gibi notlar çevrilir: `[imza]`.
- `\n` yazısı satır sonudur, aynen korunur. Satır başı/sonu boşluklar korunur.
- Tırnak için `"` ya da `“ ”`, girdideki gibi. Üç nokta `…` ya da `...` girdideki gibi.
- Kısa arayüz metinleri kısa kalsın.

## 4. Özel adlar
Kişi ve sokak adları İNGİLİZCE metindeki yazımıyla kalır (Wiktor, Abaurycy, Konechkin, Svetlana, Jemioł…). Ekler kesme işaretiyle, okunuşa göre:
Abaurycy'nin (abaurıtsı), Wiktor'un, Ligia'nın, Szulski'nin, Skalon'un, Chajat'ın.
Street = Caddesi ("Marszałkowska Caddesi"); Mr/Mrs/Ms/Miss = Bay / Bayan / Bayan / Matmazel (hitapta "Bay Szulski", "beyefendi", "hanımefendi"); Uncle = Lehçesine bak: Voronin/Sasha anne tarafı → **Dayı**, diğerleri Amca, Aunt/Auntie = Teyze (adın arkasında: "Jadzia Teyze"),
Father (papaz) = Peder, Rabbi = Haham, Madame = Madam, Your Majesty = Majesteleri.
Yerler: Warsaw=Varşova, Vistula=Vistül, Petersburg=Petersburg, Vienna=Viyana, Vienna Station=Viyana Garı, Citadel=Kale, Port Praga=Praga Limanı, Powiśle/Praga/Śródmieście aynen,
Green Square=Yeşil Meydan, Imperial Hotel=İmparatorluk Oteli, Różycki Bazaar=Różycki Pazarı, Gościnny Dwór Bazaar=Gościnny Dwór Pazarı, Bar District=Barlar Semti,
Powązki Cemetery=Powązki Mezarlığı, London Bar=Londra Barı, "Moonshine" Bar="Kaçak İçki" Barı, Lock, Stock, and Barrel=Kapak, Kundak ve Namlu, Harem=Harem,
Flying University=Uçan Üniversite, Nożyk Synagogue=Nożyk Sinagogu, St. Mary Magdalene Orthodox Church=Aziz Meryem Magdalena Ortodoks Kilisesi, Grand Avenue Hall=Büyük Cadde Salonu.

## 5. Zorunlu terimler
| EN | TR |
|---|---|
| thaumaturge / thaumaturgy | taumaturg / taumaturji |
| salutor | salutor |
| Flaw | Kusur |
| Pride (Flaw) | Kibir ("Proud" yanıt = Kibirli) |
| Perception | Sezgi |
| Observation / Conclusion | Gözlem / Çıkarım |
| Trace / imprint | İz / iz |
| Manipulation / Manipulate | Manipülasyon / Manipüle et |
| Dimension (Heart, Deed, Mind, Word) | Boyut (Kalp, Eylem, Zihin, Söz) |
| Dimension force | Boyut gücü |
| Burden (salutor's) | Yük |
| bond | bağ |
| tame | ehlileştir |
| Black Grimoire / grimoire | Kara Grimuar / grimuar |
| Focus | Odak |
| Health (Points) | Can (Puanı) |
| damage | hasar |
| action (savaşta) / Actions Queue | hamle / Hamle Sırası |
| skill | yetenek |
| Skill Upgrade | Yetenek Geliştirmesi |
| Trait | Özellik |
| state (savaşta) | durum |
| Suffering / Breakdown / Marked / Payback | Istırap / Çöküş / İşaretli / Misilleme |
| Quick / Planned / Strong / Heavy Attack | Hızlı / Planlı / Güçlü / Ağır Saldırı |
| Diversion | Şaşırtma |
| Shadow (vizyonlarda) | Gölge ("Ligia'nın Gölgesi") |
| Recklessness, Audacity, Ambition, Scheming, Vehemence | Pervasızlık, Cüret, Hırs, Entrikacılık, Hiddet |
| Fright, Negligence, Malice, Demagoguery, Selfishness, Fanaticism | Korku, İhmalkârlık, Kötücüllük, Demagoji, Bencillik, Bağnazlık |
| Bukavac, Upyr, Lelek, Morana, Veles, Golem, Djinn, Krampus | Bukavac, Upyr, Lelek, Morana, Veles, Golem, Cin, Krampus |
| temperomancer | temperomanser |
| Okhrana / Ochrana | Ohrana |
| Tsar, Tsarina, Tsarevich | Çar, Çariçe, Çareviç |
| Governor-General / Governor | Genel Vali / Vali |
| Lechites | Lehitler |
| Shivs (çete) | Şişçiler ("Shiv" = Şişçi) |
| Fifth Alley | Beşinci Geçit |
| the Fisherman | Balıkçı |
| Tweezer | Cımbız |
| White Roman | Beyaz Roman |
| WAS (Warsaw Anti-Thaumaturge Society = Varşova Anti-Taumaturg Cemiyeti) | VAC |
| Wise Woman | Bilge Kadın |
| Russkies | Moskoflar |
| moonshine / pierogi / challah | kaçak içki / pierogi / halla |
| Warsaw Courier / Daily Courier | Varşova Postası / Günlük Posta |
| Journal, Codex/Glossary, Map | Günlük, Sözlük, Harita |

## 6. Üslup
- Karakterin sesini koru: Rasputin sıcak, pullu, vaazcı; Abaurycy sokak ağzı; Ligia zeki ve iğneleyici; memurlar resmî.
- Aynı sahnede iki kişi arasındaki sen/siz tutarlı olsun. Kardeşler, çocukluk arkadaşları: sen.
- Kelime kelime çevirme; altyazı gibi rahat okunsun. Küfür ve hakaretleri yumuşatma, karşılığını kullan. Dönemin önyargılı sözleri karakterindir, tarafsızca aktarılır.
- Günlük ve Kodeks: Wiktor'un birinci ağızdan notları; geçmiş zaman -dı, samimi ve alaycı.
- Dualar, ünlü alıntılar: yerleşik Türkçe karşılığı varsa onu kullan.
