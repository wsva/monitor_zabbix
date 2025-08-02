Set objShell = CreateObject("WScript.Shell")
Set objExec = objShell.Exec("cmd /c tasklist")

strOutput = LCase(objExec.StdOut.ReadAll)

If InStr(strOutput, "zagentd.exe") = 0 Then
    ' Process not found, start it hidden
    objShell.Run "C:\zagent\zagentd.exe -c C:\zagent\zagentd.conf --start", 0, False
End If