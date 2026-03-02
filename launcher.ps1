param(
    [ValidateSet("local", "prod")]
    [string]$Mode = "local",

    [ValidateSet("up", "down", "restart", "logs", "ps")]
    [string]$Action = "up",

    [switch]$Build,
    [switch]$ForceEnv
)

$ErrorActionPreference = "Stop"

function Ensure-EnvFile {
    param(
        [string]$Target,
        [string]$Template,
        [switch]$Force
    )

    if (-not (Test-Path $Template)) {
        throw "Template not found: $Template"
    }

    if ($Force -or -not (Test-Path $Target)) {
        Copy-Item $Template $Target -Force
        Write-Host "Prepared env file: $Target"
    } else {
        Write-Host "Keeping existing env file: $Target"
    }
}

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$backendTemplate = if ($Mode -eq "prod") { "backend/.env.prod.example" } else { "backend/.env.local.example" }
$frontendTemplate = if ($Mode -eq "prod") { "frontend/.env.prod.example" } else { "frontend/.env.local.example" }
$backendModeFile = if ($Mode -eq "prod") { "backend/.env.prod" } else { "backend/.env.local" }
$frontendModeFile = if ($Mode -eq "prod") { "frontend/.env.prod" } else { "frontend/.env.local" }

Ensure-EnvFile -Target $backendModeFile -Template $backendTemplate -Force:$ForceEnv
Ensure-EnvFile -Target $frontendModeFile -Template $frontendTemplate -Force:$ForceEnv

Copy-Item $backendModeFile "backend/.env" -Force
Copy-Item $frontendModeFile "frontend/.env" -Force
Write-Host "Activated mode environment files for: $Mode"

$composeFiles = @("-f", "docker-compose.yml")
if ($Mode -eq "prod") {
    $composeFiles += @("-f", "docker-compose.prod.yml")
}

switch ($Action) {
    "up" {
        $args = @("compose") + $composeFiles + @("up", "-d")
        if ($Build) { $args += "--build" }
        docker @args
    }
    "down" {
        docker compose @composeFiles down
    }
    "restart" {
        docker compose @composeFiles down
        $args = @("compose") + $composeFiles + @("up", "-d")
        if ($Build) { $args += "--build" }
        docker @args
    }
    "logs" {
        docker compose @composeFiles logs -f --tail=100
    }
    "ps" {
        docker compose @composeFiles ps
    }
}
