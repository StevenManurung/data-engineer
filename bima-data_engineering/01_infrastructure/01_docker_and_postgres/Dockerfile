FROM python:3.9

# melakukan instalasi library pandas di image ini
RUN pip install pandas 

# mengatur direktori kerja di dalam container
WORKDIR /app

# menyalin skrip ke container
# pertama : file sumber
# kedua : file tujuan
COPY pipeline.py pipeline.py

# mendefinisikan apa yang akan dilakukan pertama kali ketika container dijalankan
# disini, akan menjalankan pipeline.py
ENTRYPOINT ("python", "pipepline.py")