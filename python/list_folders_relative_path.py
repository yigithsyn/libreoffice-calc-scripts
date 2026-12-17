from pathlib import Path


def list_folders_relative_path(document_path, relative_path):
    try:
        # Calc dosyasının bulunduğu klasör
        base_folder = Path(document_path).parent

        # Hücreden gelen bağıl klasör yolu
        relative_path = Path(str(relative_path).strip())

        # Mutlak dosya yolu kontrolü
        if relative_path.anchor:
            return "HATA: Bağıl dizin giriniz."

        # Hedef klasör
        folder = base_folder / relative_path

        # Klasörün varlığını kontrol et
        if not folder.is_dir():
            return f"HATA: Dizin bulunamadı: {folder}"

        # Alt klasörleri alfabetik olarak sırala
        folders = sorted(
            (
                entry.name
                for entry in folder.iterdir()
                if entry.is_dir()
            ),
            key=str.casefold
        )

        # Boş klasör kontrolü
        if not folders:
            return "Alt klasör bulunamadı."

        # Klasör isimlerini satır sonuyla birleştir
        return "\n".join(folders)

    except Exception as error:
        return f"HATA: {error}"


def list_folders_relative_path_split(document_path, relative_path, separator="_"):
    try:
        # Mevcut fonksiyondan klasör listesini al
        folders = list_folders_relative_path(document_path, relative_path)

        # Hata ve boş klasör kontrolü
        if folders.startswith("HATA:") or folders == "Alt klasör bulunamadı.":
            return ((folders,),)

        # Klasör isimlerini satırlara ayır
        folders = folders.splitlines()

        # İlk sütunda tam adı koru, diğer sütunlara parçaları yaz
        rows = tuple(
            (name, *name.split(separator))
            for name in folders
        )

        # En fazla sütun sayısını belirle
        max_columns = max(len(row) for row in rows)

        # Eksik sütunları boş metin ile tamamla
        return tuple(
            row + ("",) * (max_columns - len(row))
            for row in rows
        )

    except Exception as error:
        return ((f"HATA: {error}",),)


g_exportedScripts = (
    list_folders_relative_path,
    list_folders_relative_path_split,
)
