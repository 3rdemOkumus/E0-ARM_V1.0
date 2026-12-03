# E0-ARM V1.0 — Robot kol CAD portföyü

![E0-ARM V1.0 montajı](previews/assembly/iso.png)

SolidCraft ile hazırlanmış parametrik robot kolu ve paralel çeneli tutucu. Özgün `.sc` tasarımları ve `.sc.bak` yedekleri bulundukları yerde korunur. STEP çıktıları ve PNG görselleri kaynaklar değiştirilmeden üretilir.

## Dosyalar

| İçerik | Konum |
| --- | --- |
| Özgün montaj | [`E0-ARM_V1.0_Montaj.sc`](E0-ARM_V1.0_Montaj.sc) |
| Montaj STEP dosyası | [`exports/step/assemblies/E0-ARM_V1.0_Montaj.step`](exports/step/assemblies/E0-ARM_V1.0_Montaj.step) |
| Parça STEP dosyaları | [`exports/step/parts/`](exports/step/parts/) |
| Montaj görselleri | [`previews/assembly/`](previews/assembly/) |
| Parça görselleri | [`previews/parts/`](previews/parts/) |
| Özgün dosya özetleri | [`docs/source_sha256.txt`](docs/source_sha256.txt) |

Montaj görselleri [ön](previews/assembly/front.png), [sol](previews/assembly/left.png), [sağ](previews/assembly/right.png), [üst](previews/assembly/top.png), [izometrik](previews/assembly/iso.png) ve [patlatılmış](previews/assembly/exploded.png) görünümleri içerir. Yakın plan görseller [tabanı](previews/assembly/base_mechanism.png), [dirseği](previews/assembly/elbow_mechanism.png) ve [tutucuyu](previews/assembly/gripper_mechanism.png) gösterir.

## Mekanik yapı

Özgün montajın uzunluk birimi **mm**'dir. Montaj kaydında **15 farklı bileşen tasarımı ve 16 yerleştirilmiş bileşen** vardır; kılavuz çubuk iki kez kullanılmıştır. Yapı taban plakası ve gövdesinden döner tablaya, omuz bağlantısına, üst kola, dirsek bağlantısına, ön kola, bilek bağlantısına ve tutucu gövdesine uzanır. Omuz, dirsek ve bilek pimleri eklem bağlantılarında yer alır. İki çene, tutucudaki iki kılavuz çubuk üzerinde kayar.

| Hareket | Eklem tipi | Kaydedilmiş sınır |
| --- | --- | --- |
| J1 taban dönüşü | Dönel | −170° ile +170° |
| J2 omuz | Dönel | Sayısal sınır kaydedilmemiş |
| J3 dirsek | Dönel | Sayısal sınır kaydedilmemiş |
| J4 bilek | Dönel | Sayısal sınır kaydedilmemiş |
| G1 sol çene | Doğrusal | 0 ile 30 mm |
| G2 sağ çene | Doğrusal | −30 ile 0 mm |

İki çenenin doğrusal eklemleri montaj kaydında **−1 oranıyla** bağlıdır. Diğer montaj bağlantıları sabittir. `P14*` servo modelleri, `P15*` ve `P16*` dişlileri, `P18*` rulman parçaları ve `P19A` mil bileziği ayrı tasarımlar ve STEP çıktıları olarak bulunur; **bu montaja yerleştirilmemiştir**. `P03_RevC_Rotating_Table.sc` ve `P18A_RevB_Base_Bearing_Carrier.sc` ayrı revizyonlardır. Özgün montaj `P03_Rotating_Table.sc` dosyasını kullanır ve iki rulman taşıyıcı revizyonundan hiçbirini içermez. Montaj STEP dosyası ve görseller, kaydedilmiş montajı temsil eder.

STEP dosyaları geometrik veridir. Eklem davranışı özgün montaj kaydından aktarılmıştır; STEP içinde korunduğu varsayılmaz. Taşıma kapasitesi, erişim mesafesi, motor performansı, kablolama, kontrolcü, üretim toleransları veya doğrulanmış malzeme listesi hakkında iddia bulunmaz.

## Klasör düzeni

```text
*.sc, *.sc.bak             Değiştirilmemiş özgün tasarımlar ve yedekler
exports/step/parts/       Her bağımsız .sc parça tasarımının STEP çıktısı
exports/step/assemblies/  Özgün montajın STEP çıktısı
previews/assembly/        Montajın farklı görünüşleri ve yakın planları
previews/parts/           Her parçanın izometrik PNG görseli
docs/                     Kaynak özetleri ve dışa aktarım notları
scripts/                  Yeniden üretilebilir dışa aktarım komutları
```

## Çıktıları yeniden oluşturma

SolidCraft **0.51.2** veya uyumlu bir CLI sürümü ve Python 3 gerekir:

```bash
python3 scripts/build_portfolio.py
```

Betik `/tmp/squashfs-root/AppRun` altındaki açılmış AppImage'ı, `~/Applications` içindeki SolidCraft AppImage dosyasını veya `PATH` üzerindeki `solidcraft-cli` aracını bulur. Gerekirse `SOLIDCRAFT_CLI` ya da `SOLIDCRAFT_APPIMAGE` ile yol belirlenebilir. Betik 30 parça tasarımını ve montajı STEP olarak dışa aktarır, görselleri üretir, özgün `.sc` ve `.sc.bak` dosyalarının SHA-256 özetlerini kaydeder. Patlatılmış görünüş komutları [`scripts/exploded_view.json`](scripts/exploded_view.json) içindedir. Özgün dosyalar yalnızca okunur.

Doğrulama ve kalan elle kontrol adımları için [dışa aktarım notlarına](docs/EXPORT_NOTES.md) bakın. Lisans belirlenmemiştir; lisans eklenmeden önce proje sahibinin kararı gerekir.
