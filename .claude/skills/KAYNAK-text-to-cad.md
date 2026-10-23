# text-to-cad skill'leri — kaynak kaydı

- Kaynak: https://github.com/earthtojake/text-to-cad (MIT), commit 2f793659fb7bab537e2f00836e06448fc4087cb2 (2026-10-20)
- Kuran: Hive Mind, Görkem'in 2026-10-23 tarihli isteğiyle. Değiştirilmeden kopyalandı (yalnız agents/openai.yaml alınmadı).
- Alınanlar: cad, urdf, srdf, sdf, dfm, dfam-check, engineering-drawing, dxf
- Alınmayanlar: sendcutsend (sipariş), bambu-labs (yazıcıya baskı) — anayasa: satın alım/fiziksel eylem.
  gcode ve step-parts şartlı, onay bekliyor (cad skill'i step-parts'ı anar; yoksa yer tutucu parça kullanılır).
- Çalışma ortamı: cadgen==0.7.26 (PyPI Trusted Publishing: earthtojake/text-to-cad release-publish.yml), uv 0.12.24
  (GitHub attestation doğrulandı). cadgen telemetrisi kapatıldı (cadgen telemetry off).
- Not: Stark Tower settings.json'ında Bash/PowerShell yasak; bu skill'ler komut çalıştırmadan işlemez.
