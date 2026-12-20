import os
import shutil
import subprocess
import zipfile

# =====================================
# FUNGSI BANTU INPUT
# =====================================


def input_teks(pesan, contoh):
    nilai = input(f"{pesan} [contoh: {contoh}]: ").strip()
    return nilai if nilai else contoh


def input_angka(pesan, contoh):
    while True:
        nilai = input(f"{pesan} [contoh: {contoh}]: ").strip()
        if not nilai:
            return contoh
        if nilai.isdigit() and int(nilai) > 0:
            return int(nilai)
        print("Masukkan angka bulat positif yang valid!")


# =====================================
# PENGATURAN INTERAKTIF
# =====================================

print("=== PENGATURAN BOOT ANIMATION ===")
print("(Tekan Enter untuk memakai nilai contoh)\n")

LEBAR = input_angka("Lebar resolusi HP (px)", 1052)
TINGGI = input_angka("Tinggi resolusi HP (px)", 2337)
FPS = input_angka("FPS", 16)
KUALITAS_JPEG = input_angka("Kualitas JPEG (1-31, makin kecil makin bagus)", 5)

VIDEO_1 = input_teks("Nama file video pertama (part0)", "animasi_awal.mp4")
VIDEO_2 = input_teks("Nama file video kedua (part1)", "animasi_akhir.mp4")

FOLDER_HASIL = "bootanimation_build"
NAMA_ZIP = "bootanimation.zip"

# =====================================
# PERSIAPAN
# =====================================

if not shutil.which("ffmpeg"):
    raise RuntimeError("FFmpeg-nya gak ketemu. instal dulu geh!")

for video in [VIDEO_1, VIDEO_2]:
    if not os.path.exists(video):
        raise FileNotFoundError(f"File tidak ditemukan: {video}")

if os.path.exists(FOLDER_HASIL):
    shutil.rmtree(FOLDER_HASIL)

os.makedirs(FOLDER_HASIL)

# =====================================
# FUNGSI KONVERSI
# =====================================


def konversi_video(video, nama_bagian, nomor_awal):
    folder_bagian = os.path.join(FOLDER_HASIL, nama_bagian)
    os.makedirs(folder_bagian)

    pola_output = os.path.join(folder_bagian, "%03d.jpg")

    filter_video = (
        f"fps={FPS},"
        f"scale={LEBAR}:{TINGGI}:"
        "force_original_aspect_ratio=increase,"
        f"crop={LEBAR}:{TINGGI},"
        "setsar=1"
    )

    perintah = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-i",
        video,
        "-an",
        "-vf",
        filter_video,
        "-q:v",
        str(KUALITAS_JPEG),
        "-start_number",
        str(nomor_awal),
        pola_output,
    ]

    print(f"\nMengonversi {video} ke {nama_bagian}...")
    subprocess.run(perintah, check=True)

    daftar_frame = [
        berkas
        for berkas in os.listdir(folder_bagian)
        if berkas.lower().endswith(".jpg")
    ]

    return len(daftar_frame)


# =====================================
# VIDEO PERTAMA -> PART0
# =====================================

jumlah_1 = konversi_video(VIDEO_1, "part0", 1)
print(f"Video pertama: {jumlah_1} frame")

# =====================================
# VIDEO KEDUA -> PART1
# =====================================

nomor_awal_video_2 = jumlah_1 + 1
jumlah_2 = konversi_video(VIDEO_2, "part1", nomor_awal_video_2)
print(f"Video kedua: {jumlah_2} frame")

total_frame = jumlah_1 + jumlah_2

# =====================================
# MEMBUAT desc.txt
# =====================================

isi_desc = f"{LEBAR} {TINGGI} {FPS}\np 1 0 part0\nc 0 0 part1\n"
jalur_desc = os.path.join(FOLDER_HASIL, "desc.txt")

with open(jalur_desc, "w", encoding="ascii") as berkas:
    berkas.write(isi_desc)

# =====================================
# MEMBUAT ZIP
# =====================================

print(f"\nMembuat {NAMA_ZIP}...")

with zipfile.ZipFile(NAMA_ZIP, "w", compression=zipfile.ZIP_STORED) as berkas_zip:
    berkas_zip.write(jalur_desc, "desc.txt")

    for nama_bagian in ["part0", "part1"]:
        folder_bagian = os.path.join(FOLDER_HASIL, nama_bagian)

        daftar_berkas = sorted(
            os.listdir(folder_bagian), key=lambda nama: int(nama.split(".")[0])
        )

        for nama_berkas in daftar_berkas:
            jalur_berkas = os.path.join(folder_bagian, nama_berkas)
            berkas_zip.write(jalur_berkas, f"{nama_bagian}/{nama_berkas}")

# =====================================
# HASIL
# =====================================

ukuran_mb = os.path.getsize(NAMA_ZIP) / (1024 * 1024)

print("\n================================")
print("BOOT ANIMATION SELESAI!")
print("================================")
print(f"Video pertama : {jumlah_1} frame")
print(f"Video kedua   : {jumlah_2} frame")
print(f"Total frame   : {total_frame}")
print(f"Resolusi      : {LEBAR}x{TINGGI}")
print(f"FPS           : {FPS}")
print(f"Ukuran ZIP    : {ukuran_mb:.2f} MB")
print(f"Output        : {NAMA_ZIP}")
print("================================")
