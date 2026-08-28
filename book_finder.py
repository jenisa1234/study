import requests

print("================================")
print("========== BOOK FINDER =========")
print("================================")

judul = input("Masukan Judul Buku : ").strip()

if not judul:
    print("Judul buku tidak boleh kosong.")
    raise SystemExit

url = "https://openlibrary.org/search.json"

params = {
    "q": judul,
    "limit": 5
}

print("\nMencari Buku...")

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

except requests.RequestException as error:
    print(f"Gagal menghubungi Open Library API: {error}")
    raise SystemExit

except ValueError:
    print("Respons API tidak valid.")
    raise SystemExit


if not data.get("docs"):
    print("Buku tidak ditemukan.")

else:
    print("\nHasil Pencarian Buku\n")

    for i, item in enumerate(data["docs"], start=1):

        nama = item.get("title", "Tidak Ditemukan")

        penulis = item.get(
            "author_name",
            ["Tidak Ditemukan"]
        )

        penerbit = item.get(
            "publisher",
            ["Tidak Ditemukan"]
        )

        tahun = item.get(
            "first_publish_year",
            "Tidak Ditemukan"
        )

        print(f"{i}. {nama}")
        print(f"   Penulis   : {', '.join(penulis[:3])}")
        print(f"   Penerbit  : {penerbit[0]}")
        print(f"   Tahun     : {tahun}")
        print("================================")