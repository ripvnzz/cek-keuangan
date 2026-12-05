# Cek Kesehatan Keuangan

Rapor keuangan pribadi dalam 2 menit. Isi penghasilan, pengeluaran, cicilan, dan tabunganmu, lalu lihat sisa uang bulanan, rasio cicilan, dana darurat, dan satu langkah yang paling penting dikerjakan sekarang.

**Coba langsung:** https://ripvnzz.github.io/cek-keuangan/

> **English:** a free personal finance health check for people in Indonesia. Four monthly numbers become a simple report card (monthly surplus, installment-to-income ratio, emergency fund, high-interest debt, health cover), the next step on a five-step priority ladder, and a plain explainer of common investment instruments, their risks and how to check they are legal. It is education only: it never recommends a product, and your numbers never leave your device.

## Kenapa dibuat

Banyak orang mulai berinvestasi sebelum punya dana darurat, atau masih terjerat pinjol dan paylater. Alat ini membantu melihat dasar keuanganmu dulu, dengan patokan dari OJK, bank, dan perencana keuangan, tanpa menyuruhmu membeli produk apa pun.

## Bukan nasihat investasi

Alat ini tidak memilihkan produk, tidak menyusun portofolio, dan tidak menyuruh membeli atau menjual apa pun. Isinya hitungan sederhana dan penjelasan umum. Untuk saran yang sesuai kondisimu, konsultasikan dengan perencana keuangan bersertifikat atau penasihat investasi yang berizin OJK.

## Yang dihitung

| Indikator | Cara hitung | Sehat | Perlu perhatian | Bahaya |
|---|---|---|---|---|
| Sisa uang tiap bulan | (penghasilan − pengeluaran − cicilan) ÷ penghasilan | 10% atau lebih | 0 sampai di bawah 10% | minus |
| Rasio cicilan | cicilan ÷ penghasilan | 30% atau kurang | di atas 30% sampai 40% | di atas 40% |
| Dana darurat | tabungan ÷ (pengeluaran + cicilan) | sudah mencapai target | 1 bulan sampai di bawah target | di bawah 1 bulan |
| Utang berbunga tinggi | pinjol, kartu kredit, paylater | tidak ada | | ada |
| Jaminan kesehatan | BPJS Kesehatan atau asuransi | ada | belum ada | |

Cicilan ikut dihitung dalam dana darurat, karena cicilan tetap harus dibayar saat penghasilan berhenti.

Target dana darurat:

| Kondisi | Penghasilan tetap | Penghasilan tidak tetap |
|---|---|---|
| Lajang, tanpa tanggungan | 3 bulan | 6 bulan |
| Menikah, belum punya anak | 6 bulan | 9 bulan |
| Punya anak atau tanggungan lain | 9 bulan | 12 bulan |

## Urutan langkah

Alat ini menunjukkan langkah pertama yang belum beres:

1. Sisa uang tiap bulan minimal 10% dari penghasilan.
2. Punya jaminan kesehatan.
3. Tidak ada utang berbunga tinggi, dan cicilan maksimal 30% dari penghasilan.
4. Dana darurat sesuai target.
5. Belajar investasi sesuai tujuan dan jangka waktunya.

Ini urutan yang umum dipakai perencana keuangan, bukan satu-satunya urutan yang benar.

## Instrumen yang dijelaskan

Tabungan dan deposito, SBN ritel (ORI, SR, SBR, ST), reksa dana, emas, saham, dan kripto. Untuk masing-masing: biasanya dipakai untuk apa, dijamin atau tidak, cara mencairkannya, dan cara cek legalitasnya.

## Privasi

Semua hitungan berjalan di browsermu. Halaman ini tidak mengirim angkamu ke server mana pun, tidak memakai analitik, dan tidak memuat apa pun dari luar (termasuk font). Angkamu hanya disimpan di perangkatmu kalau kamu mencentang "Ingat angkaku", dan tombol "Kosongkan" menghapusnya.

## Menjalankan sendiri

Semuanya ada di satu file `index.html`. Unduh lalu buka di browser, atau jalankan:

```
python3 -m http.server
```

lalu buka http://localhost:8000.

## Tes

```
pip install playwright
python -m playwright install chromium
python3 test/smoke.py
```

Tesnya memeriksa batas setiap patokan (misalnya tabungan tepat 10% dan cicilan tepat 30% dan 40%), urutan langkah, format Rupiah, penyimpanan yang hanya terjadi kalau diminta, tidak ada permintaan ke server lain, dan tampilan di ukuran HP dan desktop.

## Sumber

Patokan:

- OJK, dana darurat lajang 3 sampai 6 bulan pengeluaran: [detikFinance](https://finance.detik.com/perencanaan-keuangan/d-8031657/gen-z-milenial-simak-ini-tips-biar-gaji-kamu-nggak-numpang-lewat)
- Dana darurat menikah tanpa anak 6 sampai 9 kali pengeluaran: [Pegadaian](https://pegadaian.co.id/artikel/keuangan/ketahui-berapa-dana-darurat-yang-wajib-kamu-punya)
- Dana darurat keluarga dengan anak sampai 12 kali pengeluaran: [Investasiku](https://www.investasiku.id/eduvest/keuangan/berapa-dana-darurat-yang-ideal)
- OJK, buku Perencanaan Keuangan Keluarga: menabung minimal 10% penghasilan dan cicilan maksimal 30%: [Bisnis.com](https://finansial.bisnis.com/read/20261115/55/2021433/10-cara-mengatur-gaji-agar-bisa-menabung)
- Waspada kalau cicilan mendekati atau melewati 40% penghasilan: [Metro TV](https://www.metrotvnews.com/read/KRXCQyPo-berapa-porsi-cicilan-yang-ideal-ini-batas-amannya)

Instrumen:

- Penjaminan LPS sampai Rp2 miliar per nasabah per bank dan syarat 3T: [Katadata](https://katadata.co.id/finansial/keuangan/6abcb22a54907/lps-pertahankan-tingkat-bunga-penjaminan-simpanan-hingga-januari-2027)
- SBN ritel dijamin negara, mulai Rp1 juta: [Bisnis.com](https://market.bisnis.com/read/20260929/92/2008037/sbr015-resmi-ditawarkan-mengenal-savings-bond-ritel-dan-cara-kerjanya)
- SBR dan ST tidak diperdagangkan: [Fortune IDN](https://www.fortuneidn.com/market/sbn-2026-jadwal-penerbitan-cara-beli-d7w03-00-dz73p-szhgrl/amp)
- Pengawasan aset kripto beralih ke OJK: [Siaran pers OJK SP 112/GKPB/OJK/VII/2025](https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Documents/Pages/Addendum-BAST-IAKD/SP%20112%20OJK%20dan%20Bappebti%20Tuntaskan%20Peralihan%20Pengawasan%20Aset%20Keuangan%20Digital.pdf)

Angka seperti Tingkat Bunga Penjaminan LPS berubah berkala, jadi alat ini sengaja tidak menuliskannya. Cek angka terbaru di lps.go.id.

## Lisensi

MIT. Silakan dipakai, diubah, dan dibagikan.

Dibuat oleh Fin bersama Claude.
