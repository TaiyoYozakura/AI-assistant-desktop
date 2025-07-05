Set WshShell = WScript.CreateObject("WScript.Shell")
Set oShellLink = WshShell.CreateShortcut(WScript.Arguments(0))
oShellLink.TargetPath = WScript.Arguments(1)
oShellLink.WorkingDirectory = WScript.Arguments(2)
oShellLink.IconLocation = WScript.Arguments(3)
oShellLink.Save
