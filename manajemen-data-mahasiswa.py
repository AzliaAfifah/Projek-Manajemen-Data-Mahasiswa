from google.colab import drive
import os
import csv

def validasi_input(pesan, min, max):
    while True:
        try:
            nilai = int(input(pesan))
            if min <= nilai <= max:
                return nilai
            print(f"Harap masukkan angka antara {min} sampai {max}.")
        except ValueError:
            print("Input tidak valid! Masukkan angka bulat.")

def konversi_bobot(nilai_akhir):
  if nilai_akhir == "A":
    return 4.0
  elif nilai_akhir == "AB":
    return 3.5
  elif nilai_akhir == "B":
    return 3.0
  elif nilai_akhir == "BC":
    return 2.5
  elif nilai_akhir == "C":
    return 2.0
  elif nilai_akhir == "D":
    return 1.0
  else:
    return 0.0

def main():
  while True:
    nama = input("Masukkan nama anda : ")

    clean = nama.replace(" ", "").replace("'", "")
    if clean.isalpha():
      break
    else:
        print("Input tidak valid. Tolong masukkan huruf saja.")

  while True:
    try :
      nim = int(input("Masukkan nim anda : "))
      break
    except ValueError:
      print("Input tidak valid. Tolong masukkan angka")

  while True:
      jurusan = input("Masukkan jurusan anda : ")

      if jurusan.replace(" ", "").isalpha():
        break
      else:
        print("Input tidak valid. Tolong masukkan huruf saja (tanpa angka/simbol).")

  semester = validasi_input("Masukkan Semester yang anda tempuh saat ini (1-8): ", 1, 8)

  jumlah_matkul = validasi_input("Masukkan jumlah mata kuliah yang diikuti: ", 1, 9)

  mata_kuliah = []

  m = 1
  while len(mata_kuliah) < jumlah_matkul:
    item = str(input(f"Masukkan mata kuliah ke-{m} : ")).strip().title()

    if item in mata_kuliah:
        print(f"Mata kuliah '{item}' sudah ada di dalam set.")
    else:
        mata_kuliah.append(item)
        print(f"Mata kuliah '{item}' berhasil ditambahkan.")
        m += 1

  total_nilai_kualitas = 0
  total_sks = 0
  hasil_akhir = []

  for i in mata_kuliah:
      print(f"\n--- Mata Kuliah : {i} ---")

      absensi = validasi_input("Masukkan Jumlah Absensi (0-15): ", 0, 15)
      tugas   = validasi_input("Masukkan Nilai Tugas (0-100): ", 0, 100)
      quiz    = validasi_input("Masukkan Nilai Quiz (0-100): ", 0, 100)
      uts     = validasi_input("Masukkan Nilai UTS (0-100): ", 0, 100)
      uas     = validasi_input("Masukkan Nilai UAS (0-100): ", 0, 100)
      sks     = validasi_input("Masukkan SKS untuk mata kuliah ini : ", 1, 6)

      nilai_absensi = (absensi / 15) * 15
      nilai_tugas = tugas * 25 / 100
      nilai_quiz = quiz * 15 / 100
      nilai_uts = uts * 25 / 100
      nilai_uas = uas * 25 / 100

      total_nilai = min(100, nilai_absensi + nilai_tugas + nilai_quiz + nilai_uts + nilai_uas)

      if total_nilai <= 49:
        nilai_akhir = "E"
      elif total_nilai <= 59:
        nilai_akhir = "D"
      elif total_nilai <= 69:
        nilai_akhir = "C"
      elif total_nilai <= 74:
        nilai_akhir = "BC"
      elif total_nilai <= 79:
        nilai_akhir = "B"
      elif total_nilai <= 84:
        nilai_akhir = "AB"
      else:
         nilai_akhir = "A"

      print(f"Nilai mata kuliah {i} : {total_nilai} ({nilai_akhir})" )

      bobot = konversi_bobot(nilai_akhir)
      kualitas = sks * bobot

      total_nilai_kualitas += kualitas
      total_sks += sks

      hasil_akhir.append({
          "Mata Kuliah": i,
          "SKS": sks,
          "Absensi": absensi,
          "Nilai Tugas": tugas,
          "Nilai Quiz": quiz,
          "Nilai UTS": uts,
          "Nilai UAS": uas,
          "Nilai Akhir": nilai_akhir
      })

  if total_sks > 0:
      ip_semester = total_nilai_kualitas / total_sks
  else:
      ip_semester = 0.0

  try:
      drive.mount('/content/drive')
      print("Google Drive telah terhubung.")
  except Exception as e:
      print(f"Gagal menghubungkan Drive: {e}")

  # Membuat data
  while True:
      path_drive = '/content/drive/My Drive/'

      print(f"--- Daftar Folder yang Sudah Anda Buat ---")

      folders = [f for f in os.listdir(path_drive) if os.path.isdir(os.path.join(path_drive, f)) and "_" in f]

      for i, folder in enumerate(folders, 1):
              print(f"{i}. 📁 {folder}")

      nama_folder = input("Buat folder baru atau masukkan nama folder yang sudah ada : ")

      if "_" not in nama_folder:
        print('Masukkan tanda "_" dalam penamaan folder, contoh : data_mahasiswa')
        continue

      clean = nama_folder.replace(" ", "").replace("_", "")
      if clean.isalpha():
        path_folder = f'/content/drive/My Drive/{nama_folder}'

        if not os.path.exists(path_folder):
          os.makedirs(path_folder, exist_ok=True)

        break
      else:
          print("Input tidak valid. Tolong masukkan huruf saja.")

  while True:
      files = [f for f in os.listdir(path_folder) if os.path.isfile(os.path.join(path_folder, f)) and "_" in f]

      if not files:
          print("Tidak ditemukan file.")
      else:
        for i, nama_file in enumerate(files, 1):
          print(f"--- Daftar File yang sudah ada dalam folder {nama_folder} ---")
          print(f"{i}. 📄 {nama_file}")

      nama_file = input("Masukkan nama file yang ingin anda buat : ")

      if "_" not in nama_file:
        print('Masukkan tanda "_" dalam penamaan file, contoh : data_mahasiswa')
        continue

      clean = nama_file.replace(" ", "").replace("_", "")
      if clean.isalpha():
        path_file = f'{path_folder}/{nama_file}.csv'

        if os.path.isfile(path_file):
            print("File ini sudah ada di folder tersebut!")
        else:
          break
      else:
        print("Input tidak valid. Tolong masukkan huruf saja.")

  try:
    with open(path_file, 'a', newline='') as new_file:
      new_file.write(f"Nama Lengkap : {nama} \n")
      new_file.write(f"NIM : {nim} \n")
      new_file.write(f"Jurusan : {jurusan} \n")
      new_file.write(f"Semester : {semester} \n")
      new_file.write(f"Total SKS : {total_sks} \n")
      new_file.write(f"Indeks Prestasi (IP) : {ip_semester:.2f} \n\n")

      kolom = ["Mata Kuliah", "SKS", "Absensi", "Nilai Tugas", "Nilai Quiz", "Nilai UTS", "Nilai UAS", "Nilai Akhir"]

      csv_writer = csv.DictWriter(new_file, fieldnames=kolom)
      csv_writer.writeheader()
      csv_writer.writerows(hasil_akhir)

    print("File berhasil di tambahkan.")

  except IOError as e:
    print(f"Terjadi kesalahan Input/Output saat menulis: {e}")

main()