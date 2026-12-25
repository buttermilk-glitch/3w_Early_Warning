# Kamus data: 27 variabel sensor 3W 2.0.0

Sumber deskripsi dan satuan: `dataset/dataset.ini` di repo petrobras/3W. Dua kolom angka `[dihitung kode]` dari 1.119 instance real.

| Sensor | Deskripsi (dataset.ini) | Kosong total (% instance) | Konstan (% instance) | Dipakai v0 |
|---|---|---|---|---|
| ABER-CKGL | Opening of the GLCK (gas lift choke) [%] | 74.4 | 21.2 | ya |
| ABER-CKP | Opening of the PCK (production choke) [%] | 73.3 | 2.1 | ya |
| ESTADO-DHSV | State of the DHSV (downhole safety valve) [0, 0.5, or 1] | 58.0 | 41.9 | ya |
| ESTADO-M1 | State of the PMV (production master valve) [0, 0.5, or 1] | 55.2 | 43.6 | ya |
| ESTADO-M2 | State of the AMV (annulus master valve) [0, 0.5, or 1] | 55.0 | 43.9 | ya |
| ESTADO-PXO | State of the PXO (pig-crossover) valve [0, 0.5, or 1] | 52.5 | 46.6 | ya |
| ESTADO-SDV-GL | State of the gas lift SDV (shutdown valve) [0, 0.5, or 1] | 57.1 | 41.6 | ya |
| ESTADO-SDV-P | State of the production SDV (shutdown valve) [0, 0.5, or 1] | 40.9 | 58.1 | ya |
| ESTADO-W1 | State of the PWV (production wing valve) [0, 0.5, or 1] | 50.1 | 48.1 | ya |
| ESTADO-W2 | State of the AWV (annulus wing valve) [0, 0.5, or 1] | 52.4 | 45.8 | ya |
| ESTADO-XO | State of the XO (crossover) valve [0, 0.5, or 1] | 52.4 | 46.8 | ya |
| P-ANULAR | Pressure in the well annulus [Pa] | 17.7 | 0.6 | ya |
| P-JUS-BS | Downstream pressure of the SP (service pump) [Pa] | 100.0 | 0.0 | tidak |
| P-JUS-CKGL | Downstream pressure of the GLCK (gas lift choke) [Pa] | 38.4 | 2.8 | ya |
| P-JUS-CKP | Downstream pressure of the PCK (production choke) [Pa] | 99.0 | 0.1 | tidak |
| P-MON-CKGL | Upstream pressure of the GLCK (gas lift choke) [Pa] | 99.8 | 0.0 | tidak |
| P-MON-CKP | Upstream pressure of the PCK (production choke) [Pa] | 35.5 | 0.0 | ya |
| P-MON-SDV-P | Upstream pressure of the production SDV (shutdown valve) [Pa] | 100.0 | 0.0 | tidak |
| P-PDG | Downhole pressure at the PDG (permanent downhole gauge) [Pa] | 26.1 | 58.3 | ya |
| PT-P | Subsea Xmas-tree pressure downstream of the PWV (production wing valve) in the production line [Pa] | 100.0 | 0.0 | tidak |
| P-TPT | Subsea Xmas-tree pressure at the TPT (temperature and pressure transducer) [Pa] | 14.2 | 3.4 | ya |
| QBS | Flow rate at the SP (service pump) [m3/s] | 100.0 | 0.0 | tidak |
| QGL | Gas lift flow rate [m3/s] | 60.2 | 26.6 | ya |
| T-JUS-CKP | Downstream temperature of the PCK (production choke) [oC] | 49.8 | 0.2 | ya |
| T-MON-CKP | Upstream temperature of the PCK (production choke) [oC] | 98.7 | 0.1 | tidak |
| T-PDG | Downhole temperature at the PDG (permanent downhole gauge) [oC] | 49.7 | 29.7 | ya |
| T-TPT | Subsea Xmas-tree temperature at the TPT (temperature and pressure transducer) [oC] | 7.5 | 1.8 | ya |

Kolom label: `class` (0 normal, 1 sampai 9 steady, 101 sampai 109 transient, kosong = tanpa label) dan `state` (status operasi sumur, anotasi ahli).

Catatan: sensor `ESTADO-*` adalah status katup (0, 0,5, atau 1), jadi 'konstan' pada sensor itu wajar dan bukan tanda sensor beku.
