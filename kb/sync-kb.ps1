# 把工作流目录（运行时主目录）镜像进本仓库 kb/，供版本管理。
# 用法：pwsh -File kb\sync-kb.ps1
# 说明：PDF、.venv、__pycache__ 不入库；docs/ 由 build_docs.py 直接生成，不在本脚本范围。

$ErrorActionPreference = "Stop"
$src = "E:\桌面\阅读\知识蒸馏工作流\knowledge-distillation-workflow"
$dst = $PSScriptRoot

$dirs = @("04-knowledge", ".agents", "scripts", "03-processing", "06-runtime", "02-sources")
foreach ($d in $dirs) {
    $s = Join-Path $src $d
    $t = Join-Path $dst $d
    robocopy $s $t /MIR /XD .venv __pycache__ .git archive /XF *.pdf .gitkeep /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "robocopy failed: $d ($LASTEXITCODE)" }
}

$files = @(
    "AGENTS.md", "README.md", "REUSE.md", "USAGE.md", "pyproject.toml",
    "workflow-copy-manifest.json"
)
foreach ($f in $files) {
    Copy-Item -LiteralPath (Join-Path $src $f) -Destination (Join-Path $dst $f) -Force
}

$count = (Get-ChildItem -LiteralPath $dst -Recurse -File | Measure-Object).Count
Write-Output "kb synchronized: $count files"
