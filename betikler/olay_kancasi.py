"""Claude Code kancası (0 token): alt ajan başlayınca/bitince veri/olaylar/<tarih>.jsonl'e satır ekler.

.claude/settings.json → hooks.SubagentStart / SubagentStop. Ajan Ofisi (agentWork/ofis) Demir Atölye'yi bu
dosyadan canlandırır. Yalnızca ajan türü ve olay adı yazılır; içerik okunmaz/yazılmaz.
Ne olursa olsun 0 ile çıkar: kanca hatası asıl işi durdurmaz.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

OLAYLAR = Path(__file__).resolve().parent.parent / "veri" / "olaylar"
OLAY = {"SubagentStart": "basladi", "SubagentStop": "bitti"}


def main() -> int:
    try:
        veri = json.loads(sys.stdin.read().lstrip("﻿") or "{}")   # PowerShell boruları BOM ekleyebilir
        olay = OLAY.get(veri.get("hook_event_name", ""))
        if not olay:
            return 0
        ajan = str(veri.get("agent_type") or veri.get("subagent_type") or "sef")
        ajan = re.sub(r"[^a-z0-9\-]", "", ajan.lower())[:40] or "sef"
        OLAYLAR.mkdir(parents=True, exist_ok=True)
        satir = {"zaman": datetime.now().isoformat(timespec="seconds"), "ajan": ajan, "olay": olay, "ayrinti": ""}
        with open(OLAYLAR / f"{date.today().isoformat()}.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(satir, ensure_ascii=False) + "\n")
    except Exception:  # noqa: BLE001 — kanca asla oturumu bozmamalı
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
