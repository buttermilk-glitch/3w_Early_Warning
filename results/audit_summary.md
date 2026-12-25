# Ringkasan audit 3W (dibuat scripts/run_audit.py, jangan diedit manual)

- Instance: 2228 (real 1119, simulasi 1089, hand-drawn 20)
- Sumur real unik dari nama file: 40
- Instance real dengan lubang timestamp: 0
- Observasi real tanpa label: 4,028,400 dari 32,872,250

## Per kelas (real)

|   class_folder |   instance |   sumur |   durasi_median_jam |   censored |   lead_time |   no_onset |   normal |   unlabeled_event |
|---------------:|-----------:|--------:|--------------------:|-----------:|------------:|-----------:|---------:|------------------:|
|              0 |        594 |       9 |                5.96 |          0 |           0 |          0 |      594 |                 0 |
|              1 |          4 |       3 |               16.6  |          0 |           4 |          0 |        0 |                 0 |
|              2 |         22 |       7 |                2.93 |         11 |          11 |          0 |        0 |                 0 |
|              3 |         32 |       2 |                5.98 |          0 |           0 |         32 |        0 |                 0 |
|              4 |        343 |       7 |                2.99 |          0 |           0 |        343 |        0 |                 0 |
|              5 |         11 |       3 |                8.73 |          4 |           7 |          0 |        0 |                 0 |
|              6 |          6 |       2 |                3.09 |          0 |           6 |          0 |        0 |                 0 |
|              7 |         36 |       6 |               46.1  |         31 |           5 |          0 |        0 |                 0 |
|              8 |         14 |       9 |               79.08 |          2 |          12 |          0 |        0 |                 0 |
|              9 |         57 |      15 |                8.93 |         11 |           3 |          0 |        0 |                43 |

## Durasi transient (jam), semua instance yang punya transient

|   class_folder |   size |   median |   min |    max |
|---------------:|-------:|---------:|------:|-------:|
|              1 |      4 |     2.73 |  1.84 |  10.86 |
|              2 |     22 |     0.65 |  0.26 |   3.22 |
|              5 |     11 |     4.98 |  0.31 |  38.2  |
|              6 |      6 |     0.2  |  0.15 |   0.69 |
|              7 |     36 |    40.17 |  4.16 | 198.79 |
|              8 |     14 |    63.02 | 22.88 | 166.37 |
|              9 |     14 |     3.43 |  0.05 |  13.66 |

## Plafon lead time (menit) = durasi transient pada kejadian yang mencapai steady

|   class_folder |   kejadian |   sumur |   median |    min |   maks |
|---------------:|-----------:|--------:|---------:|-------:|-------:|
|              1 |          4 |       3 |    163.6 |  110.2 |  651.5 |
|              2 |         11 |       7 |     85.8 |   15.6 |  193.5 |
|              5 |          7 |       3 |    153   |   34.2 | 2292.1 |
|              6 |          6 |       2 |     12.3 |    8.7 |   41.4 |
|              7 |          5 |       4 |    720.4 |  394.6 | 1991.7 |
|              8 |         12 |       9 |   2902.5 | 1372.7 | 9982.4 |
|              9 |          3 |       3 |    103.4 |   10.9 |  521.7 |

## Sumur-hari berlabel normal (tanpa instance 'unlabeled_event')

- dari folder kelas 0: 116.0 sumur-hari
- dari periode normal di dalam instance kejadian: 29.0 sumur-hari
- dari instance 'unlabeled_event' (dikeluarkan dari hasil utama): 23.7 sumur-hari

## Sensor: porsi instance real yang kosong total / konstan sepanjang instance

|               |   kosong_total |   konstan |
|:--------------|---------------:|----------:|
| T-TPT         |          0.075 |     0.018 |
| P-TPT         |          0.142 |     0.034 |
| P-ANULAR      |          0.177 |     0.006 |
| P-PDG         |          0.261 |     0.583 |
| P-MON-CKP     |          0.355 |     0     |
| P-JUS-CKGL    |          0.384 |     0.028 |
| ESTADO-SDV-P  |          0.409 |     0.581 |
| T-PDG         |          0.497 |     0.297 |
| T-JUS-CKP     |          0.498 |     0.002 |
| ESTADO-W1     |          0.501 |     0.481 |
| ESTADO-W2     |          0.524 |     0.458 |
| ESTADO-XO     |          0.524 |     0.468 |
| ESTADO-PXO    |          0.525 |     0.466 |
| ESTADO-M2     |          0.55  |     0.439 |
| ESTADO-M1     |          0.552 |     0.436 |
| ESTADO-SDV-GL |          0.571 |     0.416 |
| ESTADO-DHSV   |          0.58  |     0.419 |
| QGL           |          0.602 |     0.266 |
| ABER-CKP      |          0.733 |     0.021 |
| ABER-CKGL     |          0.744 |     0.212 |
| T-MON-CKP     |          0.987 |     0.001 |
| P-JUS-CKP     |          0.99  |     0.001 |
| P-MON-CKGL    |          0.998 |     0     |
| P-JUS-BS      |          1     |     0     |
| QBS           |          1     |     0     |
| PT-P          |          1     |     0     |
| P-MON-SDV-P   |          1     |     0     |

## Fase label x kode state (% waktu per fase, data real)

Kode state: 0 Open, 1 Shut-In, 2 Flushing Diesel, 3 Flushing Gas, 4 Bullheading, 5 Closed With Diesel, 6 Closed With Gas, 7 Restart, 8 Depressurization.

|             |   NaN |    0 |    1 |   2 |   3 |   4 |   5 |   6 |   7 |   8 |
|:------------|------:|-----:|-----:|----:|----:|----:|----:|----:|----:|----:|
| normal      |     0 | 99.4 |  0.1 | 0   | 0.1 | 0.1 | 0   | 0   | 0.2 | 0   |
| steady      |     0 | 95.9 |  0   | 1.9 | 0   | 0.3 | 0   | 0   | 2   | 0   |
| tanpa_label |   100 |  0   |  0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   |
| transient   |     0 | 75.7 | 16.8 | 0.2 | 0.3 | 0.1 | 0.1 | 5.1 | 1.2 | 0.4 |
