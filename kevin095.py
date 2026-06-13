def transpose(matriks):

    jumlah_baris = len(matriks)
    jumlah_kolom = len(matriks[0])    
    matriks_hasil = []
    
    for i in range(jumlah_kolom):
        baris_baru = []
        for j in range(jumlah_baris):
            baris_baru.append(matriks[j][i])
        matriks_hasil.append(baris_baru)
    return matriks_hasil