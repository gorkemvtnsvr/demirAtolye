# Gün sonu: karar tahtası

Görkem "günü kapat" dediğinde ya da oturum biterken o gün karar alındıysa Şef `kararlar/tahta.json`'u yazar.
Ajan Ofisi'ndeki Demir Atölye tahtası bu dosyayı gösterir.

## Biçim
```json
{
  "tarih": "2026-10-15",
  "baslik": "Gün sonu kararları",
  "kararlar": [
    {"metin": "Kol için STS3215 servo; step motor elendi (tork/ağırlık)", "proje": "goruntu-takipli-kol", "yazan": "sef"},
    {"metin": "Algılama: önce YOLO11n, sonra derinlik kamerası", "proje": "goruntu-takipli-kol", "yazan": "gorkem"}
  ],
  "guncelleme": "2026-10-15T22:10:00",
  "kaynak": "sef"
}
```

## Kurallar
- En fazla 8 madde, her `metin` en fazla 110 karakter, tek satır. Uzun gerekçe `kararlar/gunluk/<tarih>.md`'ye.
- Yalnızca Görkem'in **onayladığı** kararlar yazılır; öneri tahtaya girmez.
- `yazan: "gorkem"` olan madde Şef tarafından silinmez ya da değiştirilmez.
- Yeni günün kararları eski günün yerine geçer; eski tahta `kararlar/gunluk/<tarih>.md`'de zaten durur.
- Karar yoksa tahtaya dokunulmaz.
