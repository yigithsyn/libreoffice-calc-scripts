from pathlib import Path
from tempfile import TemporaryDirectory

from com.sun.star.awt import Point, Size
from com.sun.star.beans import PropertyValue
from matplotlib.figure import Figure


def line_graph(*args):
    document = XSCRIPTCONTEXT.getDocument()
    controller = document.getCurrentController()
    sheet = controller.getActiveSheet()
    rows = controller.getSelection().getDataArray()

    # The first column contains X and the second contains Y; skip headers and blank rows.
    points = [
        (x, y) for x, y in rows
        if isinstance(x, (int, float)) and isinstance(y, (int, float))
    ]
    if not points:
        raise ValueError("Select a range containing two numeric columns.")

    x, y = zip(*points)
    figure = Figure(figsize=(6.4, 3.6), layout="tight")
    axes = figure.subplots()
    axes.plot(x, y, "o-")
    axes.set(xlabel="X", ylabel="Y")
    axes.grid(alpha=0.3)

    context = XSCRIPTCONTEXT.getComponentContext()
    provider = context.getServiceManager().createInstanceWithContext(
        "com.sun.star.graphic.GraphicProvider", context
    )

    drawing_page = sheet.getDrawPage()
    object_name = "Matplotlib XY Grafiği"
    shape = next(
        (item for item in drawing_page if item.Name == object_name), None
    )

    with TemporaryDirectory() as temp_dir:
        image_path = Path(temp_dir) / "graph.png"
        figure.savefig(image_path, dpi=160)
        source = PropertyValue()
        source.Name = "URL"
        source.Value = image_path.as_uri()
        graphic = provider.queryGraphic((source,))

        if shape is None:
            shape = document.createInstance("com.sun.star.drawing.GraphicObjectShape")
            drawing_page.add(shape)
            shape.Name = object_name
            position = sheet.getCellRangeByName("D2").Position
            shape.setPosition(Point(position.X, position.Y))
            shape.setSize(Size(16000, 9000))

        shape.Graphic = graphic


g_exportedScripts = (line_graph,)