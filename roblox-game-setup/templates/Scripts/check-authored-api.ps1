# Fails when project-authored code uses forbidden legacy APIs (AGENTS.md section 2).
# Packages, generated folders and caches are skipped.
param([string]$ProjectRoot = (Split-Path -Parent $PSScriptRoot))
$ErrorActionPreference = 'Stop'
$ProjectRoot = (Resolve-Path -LiteralPath $ProjectRoot).Path
$excluded = @('packages', 'serverpackages', 'vendor', 'generated', '_index', '.git', 'node_modules', '__pycache__')
$extensions = @('.luau', '.lua', '.ps1', '.py', '.js', '.ts')
# Built from parts so this script does not flag itself.
$forbidden = @('Get' + 'Descendants')
$violations = [System.Collections.Generic.List[string]]::new()
$pending = [System.Collections.Generic.Stack[string]]::new()
$pending.Push($ProjectRoot)
while ($pending.Count -gt 0) {
    foreach ($entry in Get-ChildItem -LiteralPath $pending.Pop() -Force) {
        if ($entry.PSIsContainer) {
            if ($entry.Name.ToLower() -notin $excluded) { $pending.Push($entry.FullName) }
            continue
        }
        if ($entry.Extension -notin $extensions) { continue }
        foreach ($name in $forbidden) {
            foreach ($match in Select-String -LiteralPath $entry.FullName -SimpleMatch $name -CaseSensitive) {
                $relative = $entry.FullName.Substring($ProjectRoot.Length).TrimStart('\', '/')
                $violations.Add("${relative}:$($match.LineNumber): forbidden API $name")
            }
        }
    }
}
if ($violations.Count -gt 0) {
    $violations | ForEach-Object { Write-Output $_ }
    throw "Authored API policy failed ($($violations.Count) violation(s))."
}
Write-Output 'Authored API policy passed.'
