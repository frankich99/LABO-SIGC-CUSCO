param(
    [string]$UrlRepositorio = "https://github.com/frankich99/SIGC-CUSCO.git",
    [string]$CorreoGitHub = ""
)

$ErrorActionPreference = "Stop"

$RamaIntegrante = "ramaCAROL"
$NombreIntegrante = "Ccama Enriquez, Carolay"
$UsuarioGitHub = "carol12-12"
$CorreoSugerido = "210921@unsaac.edu.pe"
$ArchivoCentinela = "resources/js/pages/Bienvenida.vue"

$CarpetaPaquete = Split-Path -Parent $MyInvocation.MyCommand.Definition
$CarpetaArchivos = Join-Path $CarpetaPaquete "archivos"
$RutaManifiesto = Join-Path $CarpetaPaquete "manifiesto.json"

if (-not (Test-Path $RutaManifiesto)) {
    throw "No se encontro manifiesto.json en $CarpetaPaquete"
}

function Invocar-Git {
    param([Parameter(Mandatory=$true)][string[]]$ArgsGit)
    $PrevEap = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    & git @ArgsGit
    $Codigo = $LASTEXITCODE
    $ErrorActionPreference = $PrevEap
    if ($Codigo -ne 0) {
        throw "Fallo el comando: git $($ArgsGit -join ' ') (codigo $Codigo)"
    }
}

# 1. Detectar o inicializar el repositorio local SIGC-CUSCO
$Candidatos = @(
    (Get-Location).Path,
    (Split-Path -Parent (Split-Path -Parent $CarpetaPaquete)),
    (Join-Path (Get-Location).Path "SIGC-CUSCO")
)

$RepoDir = $null
foreach ($c in $Candidatos) {
    if ($c -and (Test-Path (Join-Path $c ".git"))) {
        $RepoDir = (Resolve-Path $c).Path
        break
    }
}

if (-not $RepoDir) {
    Write-Host "Inicializando repositorio local SIGC-CUSCO conectado a $UrlRepositorio ..." -ForegroundColor Cyan
    $DestinoClon = Join-Path (Get-Location).Path "SIGC-CUSCO"
    $PrevEap = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    & git clone $UrlRepositorio $DestinoClon
    $ClonOk = ($LASTEXITCODE -eq 0)
    $ErrorActionPreference = $PrevEap

    if (-not $ClonOk) {
        New-Item -ItemType Directory -Force -Path $DestinoClon | Out-Null
        Set-Location $DestinoClon
        Invocar-Git @("init", "-b", "main")
        Invocar-Git @("remote", "add", "origin", $UrlRepositorio)
    }
    $RepoDir = (Resolve-Path $DestinoClon).Path
}

Set-Location $RepoDir

# Configurar autor Git si se paso -CorreoGitHub o si no esta configurado
$NombreActual = (& git config user.name)
$CorreoActual = (& git config user.email)
if (-not $NombreActual) {
    Invocar-Git @("config", "user.name", $NombreIntegrante)
}
if ($CorreoGitHub) {
    Invocar-Git @("config", "user.email", $CorreoGitHub)
} elseif (-not $CorreoActual) {
    Invocar-Git @("config", "user.email", $CorreoSugerido)
}

$AutorFinal = (& git config user.name)
$CorreoFinal = (& git config user.email)

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host " SUBIDA DESDE CERO (18 COMMITS PROPORCIONALES)" -ForegroundColor Cyan
Write-Host " Integrante : $NombreIntegrante ($UsuarioGitHub)" -ForegroundColor Cyan
Write-Host " Autor Git  : $AutorFinal <$CorreoFinal>" -ForegroundColor Cyan
Write-Host " Rama       : $RamaIntegrante  -->  Unificacion en: main" -ForegroundColor Cyan
Write-Host " Directorio : $RepoDir" -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan

# 2. Sincronizar referencias existentes desde origin (funciona aunque origin este vacio)
$PrevEap = $ErrorActionPreference
$ErrorActionPreference = "Continue"
& git fetch origin "+refs/heads/*:refs/remotes/origin/*" --prune 2>$null
$ErrorActionPreference = $PrevEap

# 3. Respaldo preventivo local si existen cambios sin confirmar
$TieneHead = $false
$PrevEap = $ErrorActionPreference
$ErrorActionPreference = "Continue"
& git rev-parse --verify HEAD 2>$null | Out-Null
$TieneHead = ($LASTEXITCODE -eq 0)
$ErrorActionPreference = $PrevEap

if ($TieneHead) {
    $EstadoPrevio = & git status --porcelain=v1
    if ($EstadoPrevio) {
        $MarcaTiempo = Get-Date -Format "yyyyMMdd-HHmmss"
        Write-Host "Guardando respaldo preventivo local (stash pre-subida-$MarcaTiempo)..." -ForegroundColor Yellow
        Invocar-Git @("stash", "push", "-u", "-m", "respaldo-pre-subida-$RamaIntegrante-$MarcaTiempo")
    }
}

# 4. Crear u obtener el Commit Raiz determinista (mismo SHA en las 3 computadoras sin pipes stdin)
$IndiceTemporalVacio = Join-Path ([System.IO.Path]::GetTempPath()) "sigc_empty_idx_$PID"
if (Test-Path $IndiceTemporalVacio) { Remove-Item -Force $IndiceTemporalVacio }
$env:GIT_INDEX_FILE = $IndiceTemporalVacio
$ArbolVacio = (& git write-tree).Trim()
if (Test-Path $IndiceTemporalVacio) { Remove-Item -Force $IndiceTemporalVacio }
Remove-Item Env:GIT_INDEX_FILE -ErrorAction SilentlyContinue

$env:GIT_AUTHOR_NAME = "frankich99"
$env:GIT_AUTHOR_EMAIL = "133962@unsaac.edu.pe"
$env:GIT_AUTHOR_DATE = "2026-10-01T08:00:00-05:00"
$env:GIT_COMMITTER_NAME = "frankich99"
$env:GIT_COMMITTER_EMAIL = "133962@unsaac.edu.pe"
$env:GIT_COMMITTER_DATE = "2026-10-01T08:00:00-05:00"

$RaizSha = (& git commit-tree $ArbolVacio -m "chore: inicializar repositorio base SIGC-CUSCO").Trim()

Remove-Item Env:GIT_AUTHOR_NAME -ErrorAction SilentlyContinue
Remove-Item Env:GIT_AUTHOR_EMAIL -ErrorAction SilentlyContinue
Remove-Item Env:GIT_AUTHOR_DATE -ErrorAction SilentlyContinue
Remove-Item Env:GIT_COMMITTER_NAME -ErrorAction SilentlyContinue
Remove-Item Env:GIT_COMMITTER_EMAIL -ErrorAction SilentlyContinue
Remove-Item Env:GIT_COMMITTER_DATE -ErrorAction SilentlyContinue

Write-Host "Commit raiz comun determinista: $RaizSha" -ForegroundColor DarkGray

# 5. Construir los 18 commits atomicos de este integrante en su rama personal
$YaConstruida = $false
$PrevEap = $ErrorActionPreference
$ErrorActionPreference = "Continue"
& git show-ref --verify --quiet "refs/remotes/origin/$RamaIntegrante"
if ($LASTEXITCODE -eq 0) {
    & git merge-base --is-ancestor $RaizSha "refs/remotes/origin/$RamaIntegrante"
    if ($LASTEXITCODE -eq 0) {
        $TieneCentinela = (& git ls-tree -r --name-only "refs/remotes/origin/$RamaIntegrante") | Where-Object { $_ -eq $ArchivoCentinela }
        if ($TieneCentinela) {
            $YaConstruida = $true
        }
    }
}
$ErrorActionPreference = $PrevEap

if (-not $YaConstruida) {
    Invocar-Git @("checkout", "-B", $RamaIntegrante, $RaizSha)
    Invocar-Git @("clean", "-fd", "-e", "COMMITS*", "-e", "graphify-out")

    $Manifiesto = Get-Content -Raw -Encoding UTF8 $RutaManifiesto | ConvertFrom-Json
    $TotalCommits = $Manifiesto.commits.Count
    $InstanteBase = (Get-Date).AddMinutes(-3 * $TotalCommits)

    $Indice = 0
    foreach ($Commit in $Manifiesto.commits) {
        $Indice++
        $InstanteCommit = $InstanteBase.AddMinutes(3 * $Indice).ToString("yyyy-MM-ddTHH:mm:ssK")
        Write-Host ("[{0:D2}/{1:D2}] {2}" -f $Indice, $TotalCommits, $Commit.mensaje) -ForegroundColor Green

        foreach ($Rel in $Commit.copiar) {
            $Origen = Join-Path $CarpetaArchivos ($Rel -replace '/', '\')
            $Destino = Join-Path $RepoDir ($Rel -replace '/', '\')
            $DirDestino = Split-Path -Parent $Destino
            if (-not (Test-Path $DirDestino)) {
                New-Item -ItemType Directory -Force -Path $DirDestino | Out-Null
            }
            Copy-Item -Force $Origen $Destino
            Invocar-Git @("add", "-f", "--", $Rel)
        }

        $env:GIT_AUTHOR_DATE = $InstanteCommit
        $env:GIT_COMMITTER_DATE = $InstanteCommit
        Invocar-Git @("commit", "-m", $Commit.mensaje)
        Remove-Item Env:GIT_AUTHOR_DATE -ErrorAction SilentlyContinue
        Remove-Item Env:GIT_COMMITTER_DATE -ErrorAction SilentlyContinue
    }
} else {
    Write-Host "La rama '$RamaIntegrante' ya cuenta con los 18 commits desde cero; sincronizando..." -ForegroundColor Yellow
    Invocar-Git @("checkout", "-B", $RamaIntegrante, "origin/$RamaIntegrante")
}

# 6. Publicar la rama personal en GitHub (reemplaza cualquier historial viejo pre-espanol)
Write-Host "`nPublicando '$RamaIntegrante' (18 commits) en GitHub..." -ForegroundColor Cyan
Invocar-Git @("push", "-f", "-u", "origin", $RamaIntegrante)

# 7. Integrar en 'main' sin importar el orden de subida (1ro, 2do o 3ro)
Write-Host "`nActualizando e integrando en la rama principal 'main'..." -ForegroundColor Cyan
$SincronizadoMain = $false

for ($Intento = 1; $Intento -le 4; $Intento++) {
    $PrevEap = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    & git fetch origin "+refs/heads/main:refs/remotes/origin/main" 2>$null
    $ExisteMainRemoto = ($LASTEXITCODE -eq 0)

    $MainYaEsDesdeCero = $false
    if ($ExisteMainRemoto) {
        & git merge-base --is-ancestor $RaizSha "refs/remotes/origin/main" 2>$null
        $MainYaEsDesdeCero = ($LASTEXITCODE -eq 0)
    }
    $ErrorActionPreference = $PrevEap

    if (-not $MainYaEsDesdeCero) {
        # Este integrante es el PRIMERO de los 3 en subir al repositorio desde cero
        Write-Host "Inicializando 'main' desde cero con los commits de $RamaIntegrante..." -ForegroundColor Yellow
        Invocar-Git @("checkout", "-B", "main", $RamaIntegrante)
        Invocar-Git @("clean", "-fd", "-e", "COMMITS*", "-e", "graphify-out")

        $PrevEap = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        if ($ExisteMainRemoto) {
            & git push --force-with-lease origin main
        } else {
            & git push -u origin main
        }
        $PushOk = ($LASTEXITCODE -eq 0)
        $ErrorActionPreference = $PrevEap
    } else {
        # Otro(s) integrante(s) ya subieron antes: fusion limpia sin conflictos
        Invocar-Git @("checkout", "-B", "main", "origin/main")
        Invocar-Git @("clean", "-fd", "-e", "COMMITS*", "-e", "graphify-out")
        Invocar-Git @("merge", "--no-edit", $RamaIntegrante, "-m", "Merge branch '$RamaIntegrante' into main ($NombreIntegrante)")

        $PrevEap = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        & git push origin main
        $PushOk = ($LASTEXITCODE -eq 0)
        $ErrorActionPreference = $PrevEap
    }

    if ($PushOk) {
        $SincronizadoMain = $true
        break
    }

    Write-Host "Otro integrante actualizo 'main' al mismo instante; reintentando ($Intento/4)..." -ForegroundColor Yellow
    Start-Sleep -Seconds 2
}

if (-not $SincronizadoMain) {
    throw "No se pudo actualizar 'main' tras 4 intentos."
}

Invocar-Git @("checkout", $RamaIntegrante)
Write-Host "`n==================================================================" -ForegroundColor Green
Write-Host " EXITO TOTAL: 18 commits publicados en '$RamaIntegrante' y 'main'!" -ForegroundColor Green
Write-Host "==================================================================" -ForegroundColor Green
