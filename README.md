<h1 align="center" > 
Büyük Ölçekli Sırt Çantası Problemlerinde Genetik Algoritma ile Dinamik Programlamanın Zaman Karmaşıklığı Karşılaştırması 
</h1>

<br>

<p align="center">
  Comparative analysis of Dynamic Programming and Genetic Algorithms
  for large-scale 0/1 Knapsack optimization problems.
</p>

<br>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/NumPy-Scientific_Computing-orange?style=for-the-badge&logo=numpy" />
  <img src="https://img.shields.io/badge/Algorithm-Knapsack_Problem-success?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-Academic-lightgrey?style=for-the-badge" />
</p>

---

## 📄 Özet (Abstract)

Bu bildiri, NP-Hard sınıfında yer alan 0/1 Sırt Çantası probleminin çözümünde kesin sonuç veren Dinamik Programlama ile sezgisel bir yaklaşım olan Genetik Algoritmanın performanslarını karşılaştırmalı olarak analiz etmektedir.

Sentetik olarak üretilen **N=100**, **N=1000** ve **N=10.000** elemanlı veri setleri üzerinde yapılan deneylerde, algoritmaların zaman karmaşıklığı, bellek tüketimi ve doğruluk oranları incelenmiştir.

Elde edilen bulgular, veri boyutu **N=10.000** seviyesine ulaştığında Dinamik Programlamanın bellek kısıtlarına takılarak sistemin çökme riski ile karşılaştığını, Genetik Algoritmanın ise bellek sınırlarını aşmadan makul süreler içerisinde kabul edilebilir optimum değerler ürettiğini göstermektedir.

📘 **Full Academic Paper:** 
[Algoritma_Analizi_Makale.pdf](paper/Algoritma_Analizi_Makale.pdf)

---

## 📖 Proje Hakkında
Bu proje, **NP-Hard** sınıfında yer alan 0/1 Sırt Çantası (Knapsack) probleminin çözümünde kesin sonuç veren **Dinamik Programlama (DP)** yöntemi ile sezgisel bir yaklaşım olan **Genetik Algoritma (GA)** performanslarını karşılaştırmalı olarak analiz etmektedir. 

Çalışma kapsamında farklı boyutlardaki veri setleri üzerinde:

- ⏱️ Zaman karmaşıklığı
- 🧠 Bellek tüketimi
- 🎯 Doğruluk oranları

deneysel olarak incelenmiştir.

---

## 👥 Yazarlar (Authors)
Bu çalışma, Manisa Celal Bayar Üniversitesi Yazılım Mühendisliği Bölümü Algoritma Analizi ve Tasarımı dersi kapsamında ortaklaşa geliştirilmiştir:

<div align="center">

| İsim | GitHub |
|------|---------|
| Yusuf Can Yenilmez | [@yusufcanyenilmez](https://github.com/yusufcanyenilmez) |
| İsmail Emir Tekin | [@emirtkn](https://github.com/emirtkn) |

</div>

---

## 🛠️ Kullanılan Teknolojiler
<div align="center">

| Teknoloji | Açıklama |
|------------|-----------|
| **Python 3** | Algoritmaların geliştirilmesi |
| **NumPy** | Hızlı vektörel hesaplamalar ve GA optimizasyonu |
| **LaTeX & Overleaf** | IEEE Conference formatında akademik raporlama |

</div>

---

## 📊 Deneysel Sonuçlar

Sentetik olarak üretilen veri setlerinde algoritmaların ürettiği değerler ve harcadıkları süreler aşağıdaki tabloda özetlenmiştir:

<div align="center">

| Veri Boyutu (**N**) | Algoritma | Bulunan Değer | Süre (Saniye) |
|:-------------------:|:---------:|:--------------:|:--------------:|
|         100         | Dinamik Programlama (DP) | 3,134 | 0.0197 |
|         100         | Genetik Algoritma (GA) | 2,641 | 0.0519 |
|        1000         | Dinamik Programlama (DP) | 33,314 | 1.2192 |
|        1000         | Genetik Algoritma (GA) | 15,614 | 0.4732 |
|        10000        | Dinamik Programlama (DP) | *Memory Risk* ⚠️ | -- |
|        10000        | Genetik Algoritma (GA) | 72,471 | 4.6081 |

</div>

> 📌 **Not:** Veri boyutu **N=10.000** seviyesine ulaştığında Dinamik Programlama **O(N x W)** alan karmaşıklığı nedeniyle bellek limitlerini aşmış ve sistemi kilitlemiştir (*Memory Risk*). Genetik Algoritma ise donanım sınırlarına takılmadan makul bir sürede kabul edilebilir bir optimum çözüm üretmiştir.

---

## 📁 Proje Yapısı (Repository Structure)
```text
├── src/
│   └── knapsack_analysis.py
│       # Analiz ve algoritmaların Python kaynak kodu
│
├── paper/
│   ├── Algoritma_Analizi_Makale.tex
│   │   # Overleaf LaTeX kaynak kodları
│   │
│   └── Algoritma_Analizi_Makale.pdf
│       # Akademik bildirinin PDF çıktısı
│
├── requirements.txt
│   # Gerekli bağımlılıklar
│
└── README.md
    # Proje tanıtım ve sonuç dökümanı
```

---

## 🚀 Kurulum ve Çalıştırma
Projeyi yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz.

1. Projeyi bilgisayarınıza kopyalayın:

```bash
git clone https://github.com/yusufcanyenilmez/knapsack-ga-vs-dp.git
cd knapsack-ga-vs-dp
```

2. Gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

3. Analiz kodunu çalıştırın:

```bash
python src/knapsack_analysis.py
```