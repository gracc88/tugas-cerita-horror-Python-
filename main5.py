# nested = bersarang
# di dalam if ada if

# CERITA HORROR

print("Suatu malam, kamu sendirian di sebuah ruangan.")
print("Lampu berkedip dan tiba-tiba sebuah lemari tua terbuka sedikit...")
print("Apa yang akan kamu lakukan?")
print("1. Mendakati lemari")
print("2. Abaikan dan duduk di kursi yang kosong")
choice = int(input("= "))

if choice == 1:
    print("Kamu mendekati lemari perlahan...")
    print("Tiba-tiba sebuah tangan pucat keluar dari celah lemari!")
    print("Apa yang akan kamu lakukan?")
    print("1. Tampar tangan itu!")
    print("2. Lari ke pintu")
    choice = int(input("="))

    if choice == 1:
        print("Tangan itu menarikmu masuk!!!")
        print("Dan lemari tertutup sendirii... TAMAT!")
    elif choice == 2:
        print("Kamu lari ke pintu, tapi tiba-tiba pintunya hilang!")
        print("Tiba-tiba ada bisikan di telingamu: 'Giliranmu...")
        print("Apa yang akan kamu lakukan?")
        print("1. Balik badan dan hadapi bisikan itu")
        print("2. Lari ke jendela")
        lanjut = int(input("="))

        if lanjut == 1:
            print("Sosok tinggi itu berdiri tepat dibelakangmu!")
            print("Ia tersenyum lebar dan memakanmu... TAMAT.")
    else:
        print("Pilihan tidak valid, hantu marah dan mengejarmu!")

elif choice == 2:
    print("Kamu duduk dan mencoba tenang.")
    print("Tapi kursimu bergerak sendiri ke belakang!")
    print("Apa yang akan kamu lakukan?")
    print("1. Lompat dari kursi")
    print("2. Diam dan pura-pura mati")
    choice = int(input("= "))

    if choice == 1:
        print("Ketika kamu lompat, sesuatu menarik kakimu!")
        print("Kamu jatuh dan melihat bayangan besar di atasmu!")
        print("Apa yang akan kamu lakukan?")
        print("1. Tendang bayangan ituuuu")
        print("2. Tutup mata, pasrah, dan berdoa")
        lanjut = int(input("= "))
        
        if lanjut == 1:
            print("Kamu menendang sekencang mungkin!")
            print("Kursi itu langsung retak dan pecahhh!")
            print("Ruangan kembali normal dan kamu selamat!")
        elif lanjut == 2:
            print("Kamu menutup mata dengan pasrah dan berdoa")
            print("Saat membuka mata, kamu sudah berada di luar kelas.")
            print("Tapi kursi itu sekarang tepat dibelakangmu lalu menatapmu! Tamat")
    elif choice == 2:
        print("Anehnya, semuanya berhenti bergerak.")
        print("Tapi ada suara berbisik: 'Aku tahu kamu belum mati...'")
    else:
        print("Pilihan tidak valid, dan kursinya menelanmu tiba-tiba")