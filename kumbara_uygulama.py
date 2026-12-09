güncel_doviz_kuru=float(input("şimdi ki kuru giriniz:"))
atılan_tl_miktarı=float(input("atılan tl miktarını giriniz:"))
print(f"güncel döviz kuru: {güncel_doviz_kuru} | atılan tl miktarı: {atılan_tl_miktarı}")
toplam=atılan_tl_miktarı/güncel_doviz_kuru
print(f"toplam: {toplam}")