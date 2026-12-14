[CmdletBinding()]
param(
    [string] $ReleaseRoot,
    [string] $RepositoryRoot,
    [string] $LifecycleRoot,
    [ValidateSet('Codex', 'ClaudeCode', 'OpenCode', 'DeepSeekHarness', 'Antigravity', 'Qoder', 'AllIncluded')]
    [string[]] $Tool = @(),
    [string] $ToolRootCodex,
    [string] $ToolRootClaudeCode,
    [string] $ToolRootOpenCode,
    [string] $ToolRootAntigravity,
    [string] $ToolRootQoder,
    [Alias('ToolRootDeepSeekDesktop')]
    [string] $ToolRootDeepSeekHarness,
    [string[]] $LegacyRoot = @(),
    [string[]] $HostConfig = @(),
    [string[]] $Workspace = @(),
    [string] $OfflineBundle,
    [string] $OfflineSha256,
    [string] $OperationId,
    [string] $PlanPath,
    [string] $ExpectedPlanHash,
    [switch] $UseDefaultRoots,
    [switch] $Interactive,
    [switch] $Apply
)

$ErrorActionPreference = 'Stop'
$runner = Join-Path $PSScriptRoot 'Invoke-MALTSUserLifecycle.ps1'
& $runner -Operation install @PSBoundParameters
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
