# K-Dense bilim skill'leri — kaynak kaydı

- Kaynak: https://github.com/K-Dense-AI/scientific-agent-skills (MIT), commit 593377b (2026-10-23 klonu)
- Kuran: Hive Mind, Görkem'in 2026-10-23 isteğiyle. Ultron taraması: hiveMind/veri/guvenlik/2026-10-23-superpowers-scientific.md
- Alınanlar: primer-design (KABUL), experimental-design (ŞARTLI), statistical-analysis (ŞARTLI)
- Yapılan değişiklikler (kodla, yalnız bunlar):
  - SKILL.md ön maddesinden `allowed-tools: Read Write Edit Bash` satırı çıkarıldı (izin istemini atlatıyordu).
  - "## Citing Scientific Agent Skills" bölümü çıkarıldı (üretici makalesini işe ekletip arXiv'den çekiyordu).
  - statistical-analysis kurulum satırında pandas 2.3.3, matplotlib 3.10.7, seaborn 0.13.2 sabitlendi.
- Doğrulama: `allowed-tools|2609\.00065|OPENROUTER|generate_schematic|parallel-cli|PARALLEL_API_KEY|scientific-schematics|superpowers:` → 0 sonuç.
- Not: betikler Python ister; Stark Tower'da Bash yasak (anayasa md.9). Biyoloji ekibi kurulunca oraya taşınır.
- Upstream güncellemesi kendiliğinden alınmaz; yeni sürüm yeniden Ultron'dan geçer.
