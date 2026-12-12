# BLM101_25360859008_HavinAltunbas

# Mini CPU Akümülatör Simülatörü

Ad Soyad:Havin Altunbaş
Öğrenci Numarası:25360859008
Proje Adı:Makine Döngüsü ve Akümülatör (Accumulator) CPU 
Simülatörü 

Proje Konusu

Bu projenin amacı, Python programlama dili kullanılarak basit bir CPU akümülatör simülatörü oluşturmaktır.

Simülatör, kullanıcıdan alınan makine dili komutlarını sırayla işler. LOAD, ADD, SUB, MUL ve HALT komutlarını kullanarak akümülatör üzerinde aritmetik işlemler gerçekleştirir.

Program çalıştırıldığında kullanıcıdan en fazla 5 komut girmesi istenir. HALT komutu girildiğinde komut alma işlemi sona erer.


Program, kullanıcıdan aldığı komutları bir liste içerisinde saklar. Daha sonra bu komutları sırasıyla okuyarak ilgili işlemleri gerçekleştirir.

İşlem sırasında iki temel değişken kullanılır:

- PC (Program Counter):Programın hangi komutta olduğunu takip eder. Başlangıç değeri 0'dır.
- Akümülatör: Aritmetik işlem sonuçlarını saklar. Başlangıç değeri 0'dır.

-Kullanılan Komutlar

| Komut | Açıklama |

| LOAD | Verilen sayıyı akümülatöre yükler. |
| ADD | Verilen sayıyı akümülatöre ekler. |
| SUB | Verilen sayıyı akümülatörden çıkarır. |
| MUL | Akümülatördeki değeri verilen sayıyla çarpar. |
| HALT | Programın çalışmasını durdurur. |

Kodun Mimarisi

1. Komutları Alma

   `komutlar` isimli boş bir liste oluşturulur. Kullanıcıdan for döngüsü yardımıyla en fazla 5 komut alınır.
   Girilen komutlar `upper()` metodu ile büyük harfe çevrilir ve listeye eklenir.

3. Başlangıç Değerleri

  PC ve akümülatör değişkenleri oluşturulur. Her iki değişkene de başlangıçta 0 değeri atanır.

3. FETCH Bölümü

  Program, PC değişkenini kullanarak sıradaki komutu listeden alır ve ekrana yazdırır.

4. DECODE ve EXECUTE Bölümü

   Alınan komut `split()` metodu ile parçalara ayrılır. Komutun işlem türü belirlenir ve ilgili işlem gerçekleştirilir.

    - LOAD komutu ile akümülatöre değer atanır.
    - ADD komutu ile akümülatöre toplama işlemi uygulanır.
    - SUB komutu ile çıkarma işlemi yapılır.
    - MUL komutu ile çarpma işlemi yapılır.
    - HALT komutu ile program durdurulur. 

5. Program Sayacı ve Sonuçların Gösterilmesi

   Her işlemden sonra PC değeri bir artırılır. Programın güncel PC ve akümülatör değerleri ekrana yazdırılır.

Algoritmanın Genel Akışı

    1. Komut listesini oluştur.
    2. Kullanıcıdan en fazla 5 komut al.
    3. Girilen komutları büyük harfe çevir.
    4. PC ve akümülatör değerlerini 0 olarak başlat.
    5. Sıradaki komutu FETCH aşamasında al.
    6. Komutu DECODE aşamasında çözümle.
    7. EXECUTE aşamasında ilgili işlemi gerçekleştir.
    8. PC değerini güncelle.
    9. İşlemler tamamlanana veya HALT komutu çalıştırılana kadar devam et.
    10. Sonuçları ekrana yazdır.

ÖZET:
Bu proje sayesinde temel CPU çalışma mantığı, akümülatör kullanımı, program sayacı, komutların alınması ve işlenmesi gibi konular uygulamalı olarak gösterilmiştir.
Python'daki döngüler, koşullu ifadeler, listeler ve değişkenler kullanılarak basit bir işlemci simülasyonu gerçekleştirilmiştir.
