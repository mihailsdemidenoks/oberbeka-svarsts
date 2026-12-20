# Rezultāti un secinājumi

### Izmantotie dati

Mērījumu faili: merijumi.csv, testa_merijumi.csv; konstanšu faili: konstantes.csv, testa_konstantes.csv. Sērijas: 12, mērījumi: 60, masas m₀: 94,69, 147,69 g.

### Laboratorijas darba uzdevumi

**1. uzdevums. Sistēmas inerces moments I₀** (β = 0,95).

| m₀, g | t₀ | I₀ | ε |
|---|---|---|---|
| 94,69 | (1,1178 ± 0,0073) s | (2,475 ± 0,035)·10⁻³ kg·m² | 1,4 % |
| 147,69 | (0,905 ± 0,012) s | (2,434 ± 0,074)·10⁻³ kg·m² | 3,0 % |

**2. un 3. uzdevums. Sistēmas inerces moments I un viena atsvara inerces moments I_k atkarībā no R.**

| m₀, g | R, cm | I, 10⁻³ kg·m² | I_k, 10⁻³ kg·m² |
|---|---|---|---|
| 94,69 | 6,3 | (4,003 ± 0,072) | (0,382 ± 0,020) |
| 94,69 | 8,3 | (5,16 ± 0,15) | (0,671 ± 0,038) |
| 94,69 | 10,3 | (6,546 ± 0,064) | (1,018 ± 0,018) |
| 94,69 | 12,3 | (8,33 ± 0,13) | (1,464 ± 0,033) |
| 94,69 | 14,3 | (10,01 ± 0,30) | (1,883 ± 0,076) |
| 147,69 | 6,3 | (3,919 ± 0,077) | (0,371 ± 0,027) |
| 147,69 | 8,3 | (5,068 ± 0,058) | (0,658 ± 0,024) |
| 147,69 | 10,3 | (6,45 ± 0,16) | (1,005 ± 0,043) |
| 147,69 | 12,3 | (8,01 ± 0,13) | (1,393 ± 0,038) |
| 147,69 | 14,3 | (10,18 ± 0,22) | (1,937 ± 0,059) |

**4. uzdevums. Grafiks I = f(R²)** ir attēlā `results/plots/2b_I_no_R2.png`. Pie m₀ = 94,69 g taisne I = 0,3671·R² + 2,621·10⁻³ kg·m², R² = 0,9980. Pie m₀ = 147,69 g taisne I = 0,3757·R² + 2,440·10⁻³ kg·m², R² = 0,9992. 

### Papildu analīze

- **Kļūdas aprēķins ar Monte Karlo metodi:** ΔI₀ = 0,0343·10⁻³ kg·m², ar parciālajiem atvasinājumiem 0,0352·10⁻³ kg·m² (atšķirība 2,3 %).
- **Kļūdu ieguldījums:** laiks t dod 96,6 % no (ΔI₀)², h - 0,8 %, r - 2,6 %.
- **Šteinera teorēma, m₀ = 94,69 g:** atsvara masa no slīpuma 91,8 g, nosvērta 90,5 g (atšķirība 1,4 %).
- **Šteinera teorēma, m₀ = 147,69 g:** atsvara masa no slīpuma 93,9 g, nosvērta 90,5 g (atšķirība 3,8 %).

### Secinājumi

1. Pie m₀ = 94,69 g inerces moments palielinās, atsvarus attālinot no ass, kā paredz teorija.
2. Pie m₀ = 147,69 g inerces moments palielinās, atsvarus attālinot no ass, kā paredz teorija.
3. Pie m₀ = 94,69 g sakarība I = f(R²) ir lineāra (R² = 0,9980), kas atbilst Šteinera teorēmai.
4. Pie m₀ = 147,69 g sakarība I = f(R²) ir lineāra (R² = 0,9992), kas atbilst Šteinera teorēmai.
5. Lielāko daļu kļūdas dod laika mērījums (96,6 % no (ΔI₀)²). Precizitāti visvairāk uzlabotu vairāk atkārtotu mērījumu vai automātiska laika mērīšana, nevis precīzāks lineāls vai bīdmērs.
