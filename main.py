# Mini CPU Akümülatör Simülatörü

komutlar = [] #Komutlar isminde boş liste oluşturur kullanıcının girdiği komutları tutmak için.


# Kullanıcıdan komutları alma kısmıdır.
for i in range(5):#Burdaki döngünün amacı kullanıcıdan 5 tane komut almaktır.
    komut = input(f"{i + 1}. Komutu giriniz: ").upper()# Bu satırda kullancıdan komutlar alınır.f"{i + 1}. Komutu giriniz: bu kısım kullanıcının birinci,ikinci...komutu giriniz yazısını görmesini sağlar.upper() kısmı komutların anlaşılması için büyük harflerden oluşması gerektiği için alınan komutları büyük harfe çevirir.
    komutlar.append(komut)#bu satır alınan komutları boş olan komutlar listesine ekler.

    if komut == "HALT": #Bu satır alınan komut halt mı diye sorar.
        break # halt ise döngüyü bitirir.

#Başlangıç değerlerini alma kısmıdır.
PC = 0 # Programın hangi komutta olduğunu takip eder.Başlangıçta 0'dır çünkü Python listelerinde ilk elemanın indeksi 0'dır.
akumulator = 0 #İşlem sonuçlarını tutar bu yüzden ilk değeri sıfırdır.


# Komutları çalıştırma kısmıdır.
while PC < len(komutlar): # PC, komutların indeksini takip eder.Liste indeksleri 0'dan başladığı için PC de 0'dan başlar.  
    komut = komutlar[PC]# İşlemci komutu listeden alır.
 # FETCH: Sıradaki komutu almak içindir
    print(f"FETCH: {komut}")#Alınan komutu ekrana yazdırır.

    # DECODE ve EXECUTE bölümü bu kısımda kod çözümlenir ve yürütülür.
    parcalar = komut.split()#split() metodu metni boşluğa göre ayırır.Bunun amacı komutu anlamaktır.
    islem = parcalar[0]#Komutun ilk kısmı alınır bu hangi işlemin yapılacağını belirlemek için yapılır.

    if islem == "LOAD":#Komutun işlem kısmının LOAD olup olmadığını kontrol eder.
        akumulator = int(parcalar[1])#Komutun sayı kısmı alınıp türü değiştirilip akümülatöre atanır.
#elif, önceki if koşulu doğru değilse başka bir koşulu kontrol eder.

    elif islem == "ADD":#Komutun işlem kısmının ADD olup olmadığını kontrol eder.

        akumulator += int(parcalar[1])#Komutun sayı kısmı alınıp türü değiştirilip akümülatöre eklenir.

    elif islem == "SUB":#Komutun işlem kısmının SUB olup olmadığını kontrol eder.

        akumulator -= int(parcalar[1])#Komutun sayı kısmı alınıp türü değiştirilip akümülatöreden çıkarılır.

    elif islem == "MUL":#Komutun işlem kısmının MUL olup olmadığını kontrol eder.

        akumulator *= int(parcalar[1])#Komutun sayı kısmı alınıp türü değiştirilip akümülatördeki değer ile çarpılır.

    elif islem == "HALT":#Komutun işlem kısmının HALT olup olmadığını kontrol eder.

        print("HALT: Program durduruldu.")#Durum ekrana basılır.
        PC += 1#Program sayacını komutun indeksini geçmek için bir artırır.
        print(f"PC: {PC} | Akümülatör: {akumulator}")#PC ve akümülatör değerlerini gösterir.
        break#while döngüsünü bitirir.

    else:
        print("Hatalı komut!")#Bu bölüm, hiçbir if veya elif koşulu doğru değilse çalışır.
   
    PC += 1 # Bir sonraki komuta geçmeyi sağlar.

   
    print(f"PC: {PC} \n  Akümülatör: {akumulator}")# son değerler


