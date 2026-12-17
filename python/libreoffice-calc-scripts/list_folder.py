from pathlib import Path


def list_folder(selected_cell):
    cell_address = selected_cell.getCellAddress()
    document = XSCRIPTCONTEXT.getDocument()
    sheet = document.getSheets().getByIndex(cell_address.Sheet)
    folder_path = selected_cell.getString().strip()
    if not folder_path:
        raise ValueError(r"Enter a valid folder path. Example: C:\Measurements")

    folder = Path(folder_path)
    if not folder.is_dir():
        raise ValueError(r"Enter a valid folder path. Example: C:\Measurements")

    try:
        folder_names = sorted(
            (entry.name for entry in folder.iterdir() if entry.is_dir()),
            key=str.casefold,
        )
    except OSError as error:
        raise RuntimeError(f"Could not read folder: {folder_path}\n{error}") from error

    first_row = cell_address.Row + 1
    row_count = sheet.getRows().getCount()
    if len(folder_names) > row_count - first_row:
        raise ValueError("The folder list does not fit below the selected cell.")

    if folder_names:
        output_range = sheet.getCellRangeByPosition(
            cell_address.Column,
            first_row,
            cell_address.Column,
            first_row + len(folder_names) - 1,
        )
        output_range.setDataArray(tuple((name,) for name in folder_names))

    # Clear leftover entries from a previous, longer list.
    for row in range(first_row + len(folder_names), row_count):
        cell = sheet.getCellByPosition(cell_address.Column, row)
        if not cell.getString():
            break
        cell.setString("")


g_exportedScripts = (list_folder,)