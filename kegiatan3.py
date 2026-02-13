## Tuple berisi daftar waktu dalam sehari
waktu = ("pagi", "siang", "sore", "petang", "malam")
## Meminta input nama dari user
nama = input("Masukkan nama saudara: ")
## Meminta input jam dalam format desimal (menggunakan tipe data float)
jam = float(input("Pukul berapa sekarang: "))

## Mengecek waktu antara pukul 05.00 sampai 10.59
if 5.00 <= jam < 11.00:
    ucapan = waktu[0]
## Mengecek waktu antara pukul 11.00 sampai 14.59
elif 11.00 <= jam < 15.00:
    ucapan = waktu[1]
## Mengecek waktu antara pukul 15.00 sampai 17.59
elif 15.00 <= jam < 18.00:
    ucapan = waktu[2]
## Mengecek waktu antara pukul 18.00 sampai 18.59
elif 18.00 <= jam < 19.00:
    ucapan = waktu[3]
## Selain dari waktu di atas (setelah jam 19.00 dan sebelum jam 05.00)
else:
    ucapan = waktu[4]

## Menampilkan hasil berupa ucapan sesuai nama pengguna dan waktu
print(f"Selamat {ucapan}, {nama}.")