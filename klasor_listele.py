from pathlib import Path


def klasorleri_listele(tiklanan):
    adres = tiklanan.getCellAddress()
    if (adres.Column, adres.Row) != (0, 0):  # Yalnızca A1
        return

    belge = XSCRIPTCONTEXT.getDocument()
    sayfa = belge.getSheets().getByIndex(adres.Sheet)
    yol = sayfa.getCellRangeByName("B1").getString().strip()

    # yol = sayfa.getCellRangeByName("B1").getString().strip().strip('"')

    # if not yol:
    #     raise ValueError(r"B1'e bir klasör yolu yazın. Örnek: \\NAS\Olcumler")

    klasor = Path(yol)
    if yol.startswith("\\\\") and not klasor.is_absolute():
        raise ValueError(r"Paylaşım adını da yazın. Örnek: \\NAS\Olcumler")

    try:
        adlar = sorted(
            (oge.name for oge in klasor.iterdir() if oge.is_dir()),
            key=str.casefold,
        )
    except OSError as hata:
        raise RuntimeError(f"Klasör okunamadı: {yol}\n{hata}") from hata

    if not yol or not Path(yol).is_dir():
        raise ValueError(r"B1'e geçerli bir klasör yolu yazın. Örnek C:\Olcumler")

    adlar = sorted(
        (oge.name for oge in Path(yol).iterdir() if oge.is_dir()),
        key=str.casefold,
    )

    ilk_satir = 2  # A3
    sonraki_satir = ilk_satir + len(adlar)

    if adlar:
        aralik = sayfa.getCellRangeByPosition(0, ilk_satir, 0, sonraki_satir - 1)
        aralik.setDataArray(tuple((ad,) for ad in adlar))

    # Önceki liste daha uzunsa artan satırları temizle.
    for satir in range(sonraki_satir, sayfa.getRows().getCount()):
        hucre = sayfa.getCellByPosition(0, satir)
        if not hucre.getString():
            break
        hucre.setString("")


g_exportedScripts = (klasorleri_listele,)