# Tartışma usulü (Atölye Şefi için)

Bu dosya talimattır; yalnızca Görkem'in isteğiyle değişir.

## 0. Proje açılışı
1. Proje adı kısa, Türkçe, kebab: `projeler/<ad>/` (ör. `projeler/goruntu-takipli-kol/`).
2. `projeler/_sablon/PROJE.md` kopyalanır; "Soru" ve "Kapsam" bölümleri Görkem'le birlikte doldurulur.
3. Soru tek cümleye inmeden tur açılmaz. ("Ne yapmak istiyoruz, nasıl anlarız ki başardık?")

## 1. Turlar
| Tur | Kim | Girdi | Çıktı (projeler/<ad>/tartisma/<tarih>-<ajan>.md) |
|---|---|---|---|
| 1 | arastirmaci, proje-izci (paralel) | Soru + kapsam | Durum tespiti, benzer 3-5 proje, linkler |
| 2 | mekanik-donanim, elektronik, yazilim-yz (paralel) | Tur 1 özetleri | Her biri 2-3 yöntem; tablo: yöntem, neden, zorluk, maliyet, risk; mekanik+elektronik "Arayüz" bölümü |
| 3 | seytanin-avukati | Tur 2 özetleri | En zayıf 3 nokta, en olası başarısızlık, daha ucuz yol var mı |
| 4 | Şef | Hepsi | Sentez: önerilen yöntem + gerekçe + açık sorular. Görkem'e sorulur. |
| 5 | Şef | Görkem'in onayı | Karar kaydı `kararlar/gunluk/<tarih>.md` (aşağıda) — proje-mimari'den ÖNCE |
| 6 | proje-mimari | Karar kaydının yolu + Görkem'in onay metni | PROJE.md güncellenir |

- Ajanlara ham dosya değil, önceki turun **dosya yolu** verilir; ajan okur.
- Ajanlar birbirine itiraz edebilir; çelişki Şef sentezinde açıkça yazılır, gizlenmez.
- Küçük soruda tur atlanır. Kural: geri dönüşü pahalı karar (parça, mimari, platform) → tam masa.

## 2. Karar kaydı
Görkem onaylayınca `kararlar/gunluk/<tarih>.md` dosyasına eklenir:
```
## <proje> — <karar başlığı>
- Karar: ...
- Gerekçe: ... (kaynak/tartışma dosyası)
- Reddedilen seçenekler: ... (neden)
- Açık kalan: ...
```
Ardından tahta güncellenir (`istemler/gun_sonu.md`).
