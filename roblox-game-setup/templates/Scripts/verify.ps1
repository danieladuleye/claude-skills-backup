# Static checks: API policy, StyLua, Selene, Luau LSP types (new solver) and a Rojo build.
# Windows: powershell -NoProfile -ExecutionPolicy Bypass -File Scripts/verify.ps1
# macOS/Linux: pwsh Scripts/verify.ps1
# Installs nothing. Tools are found on PATH first, then in the VS Code extension folders.
param([string]$Definitions = '')
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Push-Location -LiteralPath $projectRoot
try {
    & (Join-Path $PSScriptRoot 'check-authored-api.ps1') -ProjectRoot $projectRoot

    function Find-Tool([string]$name, [string[]]$fallbacks) {
        $command = Get-Command $name -ErrorAction SilentlyContinue
        if ($command) { return $command.Source }
        foreach ($pattern in $fallbacks) {
            $hit = Get-ChildItem -Path $pattern -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | Select-Object -First 1
            if ($hit) { return $hit.FullName }
        }
        throw "Required tool not found: $name (install its VS Code extension or add it with rokit)."
    }

    $codeStorage = if ($env:APPDATA) {
        Join-Path $env:APPDATA 'Code/User/globalStorage'
    } else {
        Join-Path $HOME 'Library/Application Support/Code/User/globalStorage'
    }
    $extensionsDir = Join-Path $HOME '.vscode/extensions'
    $stylua = Find-Tool 'stylua' @((Join-Path $codeStorage 'johnnymorganz.stylua/stylua*'))
    $selene = Find-Tool 'selene' @((Join-Path $codeStorage 'kampfkarren.selene-vscode/selene*'))
    $lsp = Find-Tool 'luau-lsp' @((Join-Path $extensionsDir 'johnnymorganz.luau-lsp-*/bin/server*'))
    if (-not $Definitions) {
        $Definitions = Join-Path $codeStorage 'johnnymorganz.luau-lsp/globalTypes.PluginSecurity.d.luau'
    }
    if (-not (Test-Path -LiteralPath $Definitions)) {
        throw "Roblox type definitions not found: $Definitions (open the project once in VS Code with Luau LSP, or pass -Definitions)."
    }

    & $stylua --check Src
    if ($LASTEXITCODE -ne 0) { throw 'StyLua failed' }
    & $selene Src
    if ($LASTEXITCODE -ne 0) { throw 'Selene failed' }

    $temp = [IO.Path]::GetTempPath()
    $sourcemap = Join-Path $temp 'roblox-verify-sourcemap.json'
    & rojo sourcemap --include-non-scripts --output $sourcemap
    if ($LASTEXITCODE -ne 0) { throw 'Rojo sourcemap failed' }
    & $lsp analyze --platform=roblox "--definitions=$Definitions" "--sourcemap=$sourcemap" '--flag:LuauSolverV2=true' '--ignore=**/Packages/**' '--ignore=**/ServerPackages/**' Src
    if ($LASTEXITCODE -ne 0) { throw 'Luau type checking failed' }

    & rojo build -o (Join-Path $temp 'roblox-verify-build.rbxlx')
    if ($LASTEXITCODE -ne 0) { throw 'Rojo build failed' }
    Write-Output 'Static checks passed. Playtest in Studio separately.'
}
finally {
    Pop-Location
}
