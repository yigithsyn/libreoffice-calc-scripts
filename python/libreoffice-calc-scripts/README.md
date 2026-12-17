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

### `line_graph.py`

The `line_graph()` macro creates an XY line chart from the selected range on the active sheet.

- Put X values in the first column and Y values in the second, then select both columns.
- Rows containing non-numeric values (such as headers and blank rows) are skipped. An error is raised if no usable numeric pairs are found.
- The chart is added to the active sheet at cell D2. When the script is run again, the existing chart object is updated. Its internal object name remains `Matplotlib XY Grafiği` to preserve compatibility with charts created by earlier versions.

## Installation and requirements

1. Copy the script files to the Python scripts folder in your LibreOffice user profile, usually under `Scripts\python`.
2. `matplotlib` must be available in LibreOffice's Python environment for `line_graph.py`.
3. Restart LibreOffice or reload the Python macros.

LibreOffice macro security settings may affect whether Python scripts can run. The installation path and Python environment may vary depending on your operating system and LibreOffice configuration.

## Development note

Each script exports the `g_exportedScripts` variable for LibreOffice's Python macro discovery. The scripts depend on the Calc document context (`XSCRIPTCONTEXT`) and cannot be run as ordinary Python scripts outside LibreOffice.
