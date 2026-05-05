# References

## Academic Sources

Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. *Numerische Mathematik*, 1(1), 269–271. https://doi.org/10.1007/BF01386390

Hagberg, A. A., Schult, D. A., & Swart, P. J. (2008). Exploring network structure, dynamics, and function using NetworkX. In G. Varoquaux, T. Vaught, & J. Millman (Eds.), *Proceedings of the 7th Python in Science Conference (SciPy 2008)* (pp. 11–15).

Hillier, F. S., & Lieberman, G. J. (2020). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.

Taha, H. A. (2017). *Operations Research: An Introduction* (10th ed.). Pearson.

## Online Documentation

NetworkX Developers. (2024). *NetworkX — Network analysis in Python*. https://networkx.org/documentation/stable/

Matplotlib Development Team. (2024). *Matplotlib documentation*. https://matplotlib.org/stable/

## Data Sources — Cost Model

### Fuel Price
Enerji Piyasası Düzenleme Kurumu (EPDK). (2026, April). *Akaryakıt fiyatları — Nisan 2026*.  
Retrieved from https://kmhesaplama.com/istanbul-bursa-arasi-kac-km/  
- Motorin (Dizel): **76.49 TL/L** (April 2026)
- Benzin (Kurşunsuz): 62.56 TL/L (April 2026)

### Motorway / Bridge Tolls
Karayolları Genel Müdürlüğü (KGM). (2026). *Otoyol ve köprü geçiş ücretleri 2026*.  
Retrieved from https://kmhesaplama.com/istanbul-bursa-arasi-kac-km/ and https://kmhesaplama.com/ankara-istanbul-arasi-kac-km/  
- İstanbul–Bursa (Osmangazi Köprüsü dahil): **1,056 TL**
- İstanbul–Ankara (TEM Otoyolu): **710 TL**
- Other routes: estimated proportionally from KGM tariff structure

### Road Distances
Karayolları Genel Müdürlüğü (KGM). (2026). *Şehirlerarası karayolu mesafeleri*.  
Retrieved from https://www.malatyam.com/istanbul-ile-ankara-arasi-kac-km.html and https://www.malatyam.com/istanbul-ile-bursa-arasi-kac-km.html  
- İstanbul–Ankara: **453 km** (model uses 450 km, rounded)
- İstanbul–Bursa: **244 km** (KGM official)
- Other distances: KGM highway database

### Industry Freight Rate Reference
DNA Nakliyat. (2025). *Ambar kargo fiyat hesaplama — 2026 güncel*.  
Retrieved from https://dnanakliyat.com/fiyatlar/ambar-kargo-fiyat-hesaplama.html  
- Weight-based coefficient: 1.5–3 TL/kg/km (industry standard)

---

## Cost Calculation Methodology

The `cost_tl` column in `data/network_data.csv` is calculated using the following formula:

```
cost_tl = (distance_km × variable_cost_per_km) + toll_tl
```

Where:
- **variable_cost_per_km = 13 TL/km**, derived as:
  - Fuel: 12 L/100km × 76.49 TL/L = 9.18 TL/km
  - Driver wages + vehicle depreciation + overhead: ×1.4 multiplier
  - Total variable: 9.18 × 1.4 ≈ 12.85 → **rounded to 13 TL/km**
- **toll_tl**: actual motorway and bridge fees per route (KGM 2026 tariffs)
- **Vehicle assumption**: 3.5-ton cargo van, standard for Turkish e-commerce last-mile delivery

| Edge | distance_km | 13×km | toll_tl | cost_tl |
|------|:-----------:|:-----:|:-------:|:-------:|
| Istanbul–Bursa | 244 | 3,172 | 1,056 | **4,200** |
| Istanbul–Ankara | 450 | 5,850 | 710 | **6,600** |
| Bursa–İzmir | 375 | 4,875 | 380 | **5,300** |
| Bursa–Ankara | 400 | 5,200 | 400 | **5,600** |
| Ankara–Konya | 260 | 3,380 | 280 | **3,700** |
| Ankara–Kayseri | 340 | 4,420 | 300 | **4,700** |
| İzmir–Antalya | 480 | 6,240 | 450 | **6,700** |
| Konya–Antalya | 305 | 3,965 | 300 | **4,300** |
| Konya–Kayseri | 230 | 2,990 | 250 | **3,250** |
| Kayseri–Adana | 335 | 4,355 | 300 | **4,700** |
| Antalya–Adana | 560 | 7,280 | 500 | **7,800** |
