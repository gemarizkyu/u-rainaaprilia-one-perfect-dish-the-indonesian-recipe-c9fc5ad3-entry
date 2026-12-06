"""One Perfect Dish: The Indonesian Recipe Bounty.

A small deterministic program. It writes exactly one concrete Indonesian
recipe — Rawon Surabaya — to /output/entry.txt, inside the gate's
1..1000 character limit. No input, no network, no randomness, no clock:
two runs produce byte-identical output.
"""

import os

RECIPE = """RAWON SURABAYA — Sup Daging Hitam Jawa Timur (4 porsi)

Kuah hitam pekat keluak, gurih dalam, wangi daun jeruk — hangat, berani, bikin nagih.

Bahan:
- 500 g daging sapi sandung lamur, potong 3 cm
- 4 keluak, rendam air panas, ambil isinya
- 1,5 L air; 2 sdm minyak
- Bumbu halus: 6 bawang merah, 4 bawang putih, 3 kemiri sangrai, 2 cm kunyit, 1 sdt ketumbar, 1/2 sdt merica
- 2 serai, memarkan; 3 daun jeruk; 1 ruas lengkuas
- 1 sdt garam; 1 sdt gula merah; 1 sdm kecap manis
- Pelengkap: tauge pendek, telur asin, sambal, bawang goreng, kerupuk udang, nasi hangat

Cara:
1. Rebus daging 10 menit, buang airnya, isi air baru.
2. Tumis bumbu halus, serai, daun jeruk, lengkuas 5 menit api sedang sampai harum berminyak.
3. Masukkan bumbu dan keluak ke panci; masak api kecil 60-75 menit sampai daging empuk dan kuah menghitam.
4. Bumbui garam, gula, kecap; cicipi — gurih, sedikit manis, pedas ringan.
5. Sajikan panas dengan tauge, telur asin, sambal, bawang goreng, kerupuk, dan nasi hangat."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} characters, must be 1..1000")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # One short, deterministic progress line; it never enters entry.txt.
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
