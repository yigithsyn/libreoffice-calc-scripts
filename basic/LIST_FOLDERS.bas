REM  *****  BASIC  *****

Option Explicit

Sub Main

End Sub

Function LIST_FOLDERS_RELATIVE_PATH(relativePath As Variant) As Variant

    On Error GoTo ErrorHandler

    Dim provider As Object
    Dim script As Object
    Dim scriptURL As String

    Dim documentPath As String
    Dim pathText As String

    Dim result As String
    Dim folders As Variant
    Dim folderArray() As Variant

    Dim i As Long

    ' Hücreden gelen parametreyi metne dönüştür
    If IsArray(relativePath) Then
        pathText = CStr(relativePath( _
            LBound(relativePath, 1), _
            LBound(relativePath, 2)))
    Else
        pathText = CStr(relativePath)
    End If

    ' Belgenin kaydedilip kaydedilmediğini kontrol et
    If ThisComponent.URL = "" Then
        LIST_FOLDERS_RELATIVE_PATH = "Dosyayı önce kaydediniz."
        Exit Function
    End If

    ' Belgenin tam dosya yolunu al
    documentPath = ConvertFromURL(ThisComponent.URL)

    ' Python script sağlayıcısını al
    provider = ThisComponent.getScriptProvider()

    ' Python makrosunun adresi
    scriptURL = "vnd.sun.star.script:" & _
                "list_folders_relative_path.py$" & _
                "list_folders_relative_path" & _
                "?language=Python&location=user"

    ' Python makrosunu yükle
    script = provider.getScript(scriptURL)

    ' Python makrosunu çalıştır
    result = script.invoke( _
        Array(documentPath, pathText), _
        Array(), Array())

    ' Gelen metni satırlara ayır
    folders = Split(result, Chr(10))

    ' İki boyutlu sonuç dizisini oluştur
    ReDim folderArray(0 To UBound(folders), 0 To 0)

    ' Klasör isimlerini diziye aktar
    For i = 0 To UBound(folders)
        folderArray(i, 0) = folders(i)
    Next i

    ' Sonucu Calc'a döndür
    LIST_FOLDERS_RELATIVE_PATH = folderArray()

    Exit Function

ErrorHandler:

    LIST_FOLDERS_RELATIVE_PATH = _
        "HATA " & Err & " - " & Error$

End Function

Function LIST_FOLDERS_RELATIVE_PATH_SPLIT( _
    ByVal FolderPath As String, _
    Optional Separator As Variant) As Variant

    Dim Folders As Variant
    Dim Parts As Variant
    Dim Result() As Variant

    Dim i As Long
    Dim j As Long
    Dim MaxColumns As Long
    Dim FolderName As String

    If IsMissing(Separator) Then
        Separator = "_"
    End If

    Folders = LIST_FOLDERS_RELATIVE_PATH(FolderPath)

    If Not IsArray(Folders) Then
        LIST_FOLDERS_RELATIVE_PATH_SPLIT = Folders
        Exit Function
    End If

    MaxColumns = 0

    For i = LBound(Folders, 1) To UBound(Folders, 1)

        FolderName = CStr(Folders(i, LBound(Folders, 2)))
        Parts = Split(FolderName, Separator)

        If UBound(Parts) + 1 > MaxColumns Then
            MaxColumns = UBound(Parts) + 1
        End If

    Next i

    ReDim Result(0 To UBound(Folders, 1) - LBound(Folders, 1), _
                 0 To MaxColumns)

    For i = LBound(Folders, 1) To UBound(Folders, 1)

        FolderName = CStr(Folders(i, LBound(Folders, 2)))
        Parts = Split(FolderName, Separator)

        Result(i - LBound(Folders, 1), 0) = FolderName

        For j = 0 To UBound(Parts)
            Result(i - LBound(Folders, 1), j + 1) = Parts(j)
        Next j

    Next i

    LIST_FOLDERS_RELATIVE_PATH_SPLIT = Result

End Function

Function GET_DOCUMENT_PATH() As String
    GET_DOCUMENT_PATH = ConvertFromURL(ThisComponent.URL)
End Function
