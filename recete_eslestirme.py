
import pandas as pd
df = pd.read_excel("Proje Çalışması.xlsx", sheet_name="HESAPLAMA")

# Reçete anahtar kelimeleri
recete_map = {
    'JELATİNLİ ÜRÜNLER (2-10GR ARASI)': ['YÜZÜK', 'SNOOPY', 'ÇİLEK', 'BARBIE', 'AYICIK', 'VİŞNE', 'SOLUCAN'],
    'JELATİN VE NİŞASTALI ÜRÜNLER': ['DONDURMA', 'KALP', 'NEON', 'SB'],
    'JELATİN PEKTİNLİ ÜRÜNLER': ['ŞEFTALİ'],
    'JELATİNSİZ-PEKTİNLİ ÜRÜNLER': ['LOKUM'],
    'NİŞASTALI (LG 7015)': ['MEYVE DİLİM']
}

# Bekleme süreleri (saat cinsinden)
bekleme_sureleri = {
    'JELATİNLİ ÜRÜNLER (2-10GR ARASI)': 24,
    'JELATİN VE NİŞASTALI ÜRÜNLER': 36,
    'JELATİN PEKTİNLİ ÜRÜNLER': 36,
    'JELATİNSİZ-PEKTİNLİ ÜRÜNLER': 48,
    'NİŞASTALI (LG 7015)': 72
}
# Yeni sütunlar oluştur
df['Reçete Türü'] = ''
df['Bekleme Süresi'] = 0

# Her satırda eşleştirme yap
for i, row in df.iterrows():
    metin = f"{str(row['KALIP İSMİ']).upper()} {str(row['ÜRÜN ADI']).upper()}"
    
    for recete, kelimeler in recete_map.items():
        if any(kelime in metin for kelime in kelimeler):
            df.at[i, 'Reçete Türü'] = recete
            df.at[i, 'Bekleme Süresi'] = bekleme_sureleri[recete]
            break  # Eşleşme bulunduysa döngüden çık
df.to_excel("hesaplama_guncellenmis.xlsx", index=False)
print(df[['KALIP İSMİ', 'ÜRÜN ADI', 'Reçete Türü', 'Bekleme Süresi']].head(10))
