from pathlib import Path
from tempfile import TemporaryDirectory

from com.sun.star.awt import Point, Size
from com.sun.star.beans import PropertyValue
from matplotlib.figure import Figure


def xy_grafigi(*args):
    belge = XSCRIPTCONTEXT.getDocument()
    denetleyici = belge.getCurrentController()
    sayfa = denetleyici.getActiveSheet()
    satirlar = denetleyici.getSelection().getDataArray()

    # İlk sütun X, ikinci sütun Y. Başlık ve boş satırları atla.
    noktalar = [
        (x, y) for x, y in satirlar
        if isinstance(x, (int, float)) and isinstance(y, (int, float))
    ]
    if not noktalar:
        raise ValueError("İki sayısal sütun içeren bir aralık seçin.")

    x, y = zip(*noktalar)
    figur = Figure(figsize=(6.4, 3.6), layout="tight")
    eksen = figur.subplots()
    eksen.plot(x, y, "o-")
    eksen.set(xlabel="X", ylabel="Y")
    eksen.grid(alpha=0.3)

    ctx = XSCRIPTCONTEXT.getComponentContext()
    saglayici = ctx.getServiceManager().createInstanceWithContext(
        "com.sun.star.graphic.GraphicProvider", ctx
    )

    cizim = sayfa.getDrawPage()
    ad = "Matplotlib XY Grafiği"
    sekil = next(
        (nesne for nesne in cizim if nesne.Name == ad), None
    )

    with TemporaryDirectory() as gecici:
        dosya = Path(gecici) / "grafik.png"
        figur.savefig(dosya, dpi=160)
        kaynak = PropertyValue()
        kaynak.Name = "URL"
        kaynak.Value = dosya.as_uri()
        grafik = saglayici.queryGraphic((kaynak,))

        if sekil is None:
            sekil = belge.createInstance("com.sun.star.drawing.GraphicObjectShape")
            cizim.add(sekil)
            sekil.Name = ad
            konum = sayfa.getCellRangeByName("D2").Position
            sekil.setPosition(Point(konum.X, konum.Y))
            sekil.setSize(Size(16000, 9000))

        sekil.Graphic = grafik


g_exportedScripts = (xy_grafigi,)