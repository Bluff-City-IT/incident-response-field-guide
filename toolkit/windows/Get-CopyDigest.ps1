#requires -Version 7.2
# Windows PowerShell host: use PowerShell 7 on Windows. No elevation needed.
# See toolkit/README.md. Use trusted local directories and a closed evidence copy.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$EvidenceId,
    [Parameter(Mandatory)][string]$SourceFile,
    [Parameter(Mandatory)][string]$NewRecord
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$writer = $null
$inputStream = $null
$recordStream = $null
$step = 'validation'
try {
    if (-not $IsWindows -or $EvidenceId -cnotmatch '\A[A-Za-z0-9][A-Za-z0-9_-]{0,47}\z') {
        throw 'unsupported platform or ID'
    }
    foreach ($item in @($SourceFile, $NewRecord)) {
        if ($item -notmatch '\A[A-Za-z]:\\[^:]+\z' -or
            [IO.DriveInfo]::new($item.Substring(0,3)).DriveType -notin @('Fixed','Removable')) {
            throw 'use local absolute paths'
        }
    }
    $entry = [IO.FileInfo]::new($SourceFile)
    if (-not $entry.Exists -or ($entry.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw 'invalid source'
    }
    $step = 'create new record'
    $recordStream = [IO.File]::Open($NewRecord, 'CreateNew', 'Write', 'None')
    $writer = [IO.StreamWriter]::new($recordStream, [Text.UTF8Encoding]::new($false))
    $writer.AutoFlush = $true
    $writer.WriteLine("$([DateTime]::UtcNow.ToString('o'))`tSTART`t$EvidenceId")
    $step = 'open and hash'
    $inputStream = [IO.File]::Open($SourceFile, 'Open', 'Read', 'Read')
    $size = $inputStream.Length
    $stamp = $entry.LastWriteTimeUtc
    $hash = (Get-FileHash -InputStream $inputStream -Algorithm SHA256).Hash.ToLowerInvariant()
    $entry.Refresh()
    if ($entry.Length -ne $size -or $entry.LastWriteTimeUtc -ne $stamp -or $hash -cnotmatch '^[a-f0-9]{64}$') {
        throw 'copy changed'
    }
    $step = 'write result'
    $writer.WriteLine("$([DateTime]::UtcNow.ToString('o'))`tOK`t$EvidenceId`t$size`tSHA256`t$hash")
} catch {
    $errorLine = "$([DateTime]::UtcNow.ToString('o'))`tFAILED`t$step"
    [Console]::Error.WriteLine($errorLine)
    if ($null -ne $writer) { $writer.WriteLine($errorLine) }
    exit 1
} finally {
    if ($null -ne $inputStream) { $inputStream.Dispose() }
    if ($null -ne $writer) { $writer.Dispose() }
    if ($null -ne $recordStream) { $recordStream.Dispose() }
}
