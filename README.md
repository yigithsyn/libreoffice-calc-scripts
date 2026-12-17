# LibreOffice Calc Helper Scripts

This project contains Python helper scripts for use in LibreOffice Calc. The scripts work with cells and selections in a Calc document.

## Scripts

### `list_folder.py`

The `list_folder(selected_cell)` macro reads a folder path from the selected
cell and writes the names of its immediate subfolders, sorted alphabetically
(case-insensitively), below that cell in the same column.

- Enter a valid folder path in a cell (for example, `C:\Measurements` in A1),
  select that cell, and run the `list_folder` macro.
- The result starts in the cell directly below the selected cell. Reserve that
  column for the output; leftover entries from a previous, longer result are
  cleared until the first empty cell.
- If the folder does not exist or cannot be read, the macro raises an error.
- The output must fit below the selected cell; otherwise the macro raises an
  error.

### `line_graph.py`

The `line_graph()` macro creates an XY line chart from the selected range on the active sheet.

- Put X values in the first column and Y values in the second, then select both columns.
- Rows containing non-numeric values (such as headers and blank rows) are skipped. An error is raised if no usable numeric pairs are found.
- The chart is added to the active sheet at cell D2. When the script is run again, the existing chart object is updated. Its internal object name remains `Matplotlib XY Grafiği` to preserve compatibility with charts created by earlier versions.

### `list_folders_relative_path.py`

The parent repository also contains a relative-folder-listing helper for
LibreOffice documents. Unlike `list_folder.py`, it resolves a folder relative
to the saved Calc document instead of reading an absolute path from a cell.

The script exports two functions:

- `list_folders_relative_path(document_path, relative_path)` returns the
  immediate subfolder names as a line-separated string.
- `list_folders_relative_path_split(document_path, relative_path, separator="_")`
  returns a two-dimensional result containing the full folder name in the first
  column and the name split by `separator` in the following columns.

The matching `basic/LIST_FOLDERS.bas` module provides Calc user functions:

- `LIST_FOLDERS_RELATIVE_PATH(relativePath)` lists folders relative to the
  document location.
- `LIST_FOLDERS_RELATIVE_PATH_SPLIT(folderPath; separator)` lists folder names
  and split parts. The default separator is `_`.
- `GET_DOCUMENT_PATH()` returns the saved document's local file-system path.

The Calc document must be saved before relative paths can be resolved. Relative
paths must not have a drive or root prefix.

## Installation and requirements

1. Copy the script files to the Python scripts folder in your LibreOffice user profile, usually under `Scripts\python`.
2. `matplotlib` must be available in LibreOffice's Python environment for `line_graph.py`.
3. Restart LibreOffice or reload the Python macros.
4. Import `basic/LIST_FOLDERS.bas` into LibreOffice Basic if you want to use
   the relative-folder user functions or call Python macros from Basic.

LibreOffice macro security settings may affect whether Python scripts can run. The installation path and Python environment may vary depending on your operating system and LibreOffice configuration.

## Development note

Each script exports the `g_exportedScripts` variable for LibreOffice's Python macro discovery. The scripts depend on the Calc document context (`XSCRIPTCONTEXT`) and cannot be run as ordinary Python scripts outside LibreOffice.
