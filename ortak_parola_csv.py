#!/usr/bin/python3
import csv
from collections import defaultdict
import sys

def find_duplicate_hashes_from_text_file(ntds_text_file):
    hash_dict = defaultdict(list)

    with open(ntds_text_file, 'r') as file:
        for line in file:
            parts = line.strip().split(':')
            if len(parts) > 3:
                user, ntlm_hash = parts[0], parts[3]
                hash_dict[ntlm_hash].append(user)

    duplicates = {k: v for k, v in hash_dict.items() if len(v) > 1}
    return duplicates

def mask_hash(hash_value):
    if len(hash_value) > 4:
        return hash_value[:2] + '*' * (len(hash_value) - 4) + hash_value[-2:]
    return hash_value

def write_to_csv(duplicates, output_csv_file):
    with open(output_csv_file, mode='w', newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(['Hash', 'Kullanıcılar'])  # CSV başlıkları

        for hash_value, users in duplicates.items():
            masked_hash = mask_hash(hash_value)  # Hash'i maskele
            writer.writerow([masked_hash, ', '.join(users)])  # Kullanıcıları aynı satırda yazdır

def main(ntds_text_file, output_csv_file):
    duplicates = find_duplicate_hashes_from_text_file(ntds_text_file)

    if duplicates:
        write_to_csv(duplicates, output_csv_file)
        print(f"Aynı hash'e sahip kullanıcılar ve maskelenmiş hash'ler {output_csv_file} dosyasına yazıldı.")
    else:
        print("Aynı hash'e sahip kullanıcı bulunamadı.")

# Kullanıcıdan dosya yollarını alalım
ntds_text_file = sys.argv[1] # NTDS.dit metin dosyasının yolu
output_csv_file = "output_hashes.csv"  # Çıktı CSV dosyasının adı

if __name__ == "__main__":
    main(ntds_text_file, output_csv_file)
