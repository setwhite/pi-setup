<#
.SYNOPSIS
链接 AGENTS.md 与 skills。指定 -Prompts 时也链接提示模板目录。

.DESCRIPTION
真源内容留在原地，本地只留链接，改动直接落进真源。
真源约定：AGENTS.md 放在 <Source>\AGENTS.md 或 <Source>\config\AGENTS.md，skills 目录放在 <Source>\skills。
被替换的实体文件与目录移到 <Local 同级>\<Local 名字>.backup-<时间戳>\。

.PARAMETER Local
本地 agent 目录，默认 $HOME\.pi\agent。

.PARAMETER Source
真源目录，默认脚本所在仓库根。

.PARAMETER Prompts
一并链接整个 <Source>\prompts 目录，不合并已有模板。

.PARAMETER DryRun
只打印将要执行的操作。

.EXAMPLE
.\scripts\link-agent-resources.ps1 -DryRun

.EXAMPLE
.\scripts\link-agent-resources.ps1 -Local D:\work\agent -Source D:\work\pi-setup
#>
[CmdletBinding()]
param(
    [string]$Local = (Join-Path $HOME '.pi\agent'),
    [string]$Source = '',
    [switch]$DryRun,
    [switch]$Prompts
)

$ErrorActionPreference = 'Stop'

function Write-Step {
    param([string]$Message)
    Write-Host $Message
}

function Stop-WithError {
    param([string]$Message)
    Write-Host "错误: $Message" -ForegroundColor Red
    exit 1
}

function Get-ReparseAttributes {
    param([string]$Path)
    try {
        return [System.IO.File]::GetAttributes($Path)
    }
    catch {
        return $null
    }
}

function Get-LinkTarget {
    param([string]$Path)
    $item = Get-Item -LiteralPath $Path -Force -ErrorAction SilentlyContinue
    if ($null -ne $item -and $null -ne $item.PSObject.Properties['Target'] -and $item.Target) {
        return @($item.Target)[0]
    }
    return ''
}

function Remove-Link {
    param([string]$Path)
    $attributes = [System.IO.File]::GetAttributes($Path)
    if ($attributes -band [System.IO.FileAttributes]::Directory) {
        [System.IO.Directory]::Delete($Path, $false)
    }
    else {
        [System.IO.File]::Delete($Path)
    }
}

if ([string]::IsNullOrWhiteSpace($Source)) {
    $Source = Split-Path -Parent $PSScriptRoot
}
$Local = [System.IO.Path]::GetFullPath($Local)
$Source = [System.IO.Path]::GetFullPath($Source)

if ($Local.TrimEnd('\') -eq $Source.TrimEnd('\')) {
    Stop-WithError '本地目录与真源目录相同，无需链接'
}

$agentsTarget = $null
foreach ($candidate in @((Join-Path $Source 'AGENTS.md'), (Join-Path $Source 'config\AGENTS.md'))) {
    if (Test-Path -LiteralPath $candidate -PathType Leaf) {
        $agentsTarget = $candidate
        break
    }
}
if ($null -eq $agentsTarget) {
    Stop-WithError "在 $Source 下找不到 AGENTS.md 或 config\AGENTS.md"
}

$skillsTarget = Join-Path $Source 'skills'
if (-not (Test-Path -LiteralPath $skillsTarget -PathType Container)) {
    Stop-WithError "在 $Source 下找不到 skills 目录"
}

$promptsTarget = Join-Path $Source 'prompts'
if ($Prompts -and -not (Test-Path -LiteralPath $promptsTarget -PathType Container)) {
    Stop-WithError "在 $Source 下找不到 prompts 目录"
}

$script:backupDir = $null

function Move-ToBackup {
    param([string]$Path)
    if ($null -eq $script:backupDir) {
        $parent = Split-Path -Parent $Local
        $leaf = Split-Path -Leaf $Local
        $script:backupDir = Join-Path $parent ($leaf + '.backup-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
        Write-Step "备份目录: $script:backupDir"
        New-Item -ItemType Directory -Path $script:backupDir -Force | Out-Null
    }
    try {
        Move-Item -LiteralPath $Path -Destination $script:backupDir -Force
    }
    catch {
        Stop-WithError "移动失败: $Path（路径被占用时先退出正在使用它的程序，例如 pi）"
    }
    Write-Step "已备份: $Path"
}

# Windows PowerShell 5.1 的 New-Item 不传 SYMBOLIC_LINK_FLAG_ALLOW_UNPRIVILEGED_CREATE，
# 开了开发者模式也会报“需要管理员权限”，所以直接调 Win32 API 并带上该标志。
function New-Symlink {
    param([string]$Target, [string]$LinkPath)

    if (-not ('Win32.SymlinkApi' -as [type])) {
        Add-Type -Namespace Win32 -Name SymlinkApi -MemberDefinition @'
[DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
public static extern bool CreateSymbolicLink(string linkPath, string targetPath, int flags);
'@
    }

    $flags = 0x2
    if (Test-Path -LiteralPath $Target -PathType Container) {
        $flags = $flags -bor 0x1
    }

    if (-not [Win32.SymlinkApi]::CreateSymbolicLink($LinkPath, $Target, $flags)) {
        $code = [System.Runtime.InteropServices.Marshal]::GetLastWin32Error()
        $reason = (New-Object System.ComponentModel.Win32Exception($code)).Message
        Write-Host "创建链接失败: $LinkPath" -ForegroundColor Red
        Write-Host "$reason (Win32 $code)"
        Write-Host 'Windows 上先开开发者模式，或以管理员运行 PowerShell。'
        exit 1
    }
}

function Set-ResourceLink {
    param([string]$Label, [string]$LinkPath, [string]$Target)

    $attributes = Get-ReparseAttributes $LinkPath
    $action = '新建链接'

    if ($null -ne $attributes) {
        if ($attributes -band [System.IO.FileAttributes]::ReparsePoint) {
            $current = Get-LinkTarget $LinkPath
            if ($current -eq $Target) {
                Write-Step "$Label 已链接到 $Target，跳过"
                return
            }
            if ($current) {
                $action = "替换指向 $current 的旧链接"
            }
            else {
                $action = '替换旧的链接'
            }
        }
        else {
            $action = '备份实体文件后链接'
        }
    }

    if ($DryRun) {
        Write-Step ('[dry-run] ' + $Label + ': ' + $action + ' -> ' + $Target)
        return
    }

    if ($null -ne $attributes) {
        if ($attributes -band [System.IO.FileAttributes]::ReparsePoint) {
            Remove-Link $LinkPath
        }
        else {
            Move-ToBackup $LinkPath
        }
    }

    New-Symlink -Target $Target -LinkPath $LinkPath

    if (-not (Get-LinkTarget $LinkPath)) {
        Stop-WithError "创建后不是符号链接: $LinkPath"
    }
    if (-not (Test-Path -LiteralPath $LinkPath)) {
        Stop-WithError "链接无法解析: $LinkPath -> $Target"
    }
    Write-Step "$Label -> $Target"
}

if (-not $DryRun) {
    New-Item -ItemType Directory -Path $Local -Force | Out-Null
}

Set-ResourceLink -Label 'AGENTS.md' -LinkPath (Join-Path $Local 'AGENTS.md') -Target $agentsTarget
Set-ResourceLink -Label 'skills' -LinkPath (Join-Path $Local 'skills') -Target $skillsTarget
if ($Prompts) {
    Set-ResourceLink -Label 'prompts' -LinkPath (Join-Path $Local 'prompts') -Target $promptsTarget
}

if ($DryRun) {
    Write-Step "dry-run 结束，未做任何改动。真源: $Source，本地: $Local"
}
else {
    Write-Step "完成: $Local 已链接到 $Source"
}
