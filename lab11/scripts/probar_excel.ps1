<#
.SYNOPSIS
    Audita y recalcula Burndown_SIGC_CUSCO_Sprint6.xlsx en Microsoft Excel COM real,
    verifica 0 errores de formula en las 5 hojas, valida el recalculo dinamico en copia temporal,
    exporta Burndown Sprint 6 a PDF -> PNG (400 DPI recortado) y guarda excel\validacion_excel.json.
#>

$ErrorActionPreference = "Stop"

$RootDir     = Split-Path -Parent $PSScriptRoot
$ExcelPath   = Join-Path $RootDir "excel\Burndown_SIGC_CUSCO_Sprint6.xlsx"
$JsonOutPath = Join-Path $RootDir "excel\validacion_excel.json"
$ImgOutPath  = Join-Path $RootDir "img\fig6_excel_burndown_real.png"
$PythonExe   = "C:\laragon\bin\python\python-3.12\python.exe"

if (-not (Test-Path $ExcelPath)) {
    throw "No se encontro el libro Excel en: $ExcelPath"
}

$TempDir     = [System.IO.Path]::GetTempPath()
$TempPdf     = Join-Path $TempDir ("burndown_sigc_s6_" + [guid]::NewGuid().ToString("N") + ".pdf")
$TempAudit   = Join-Path $TempDir ("burndown_sigc_audit_" + [guid]::NewGuid().ToString("N") + ".xlsx")
$TempCopy    = Join-Path $TempDir ("burndown_sigc_recalc_" + [guid]::NewGuid().ToString("N") + ".xlsx")
$TempPy      = Join-Path $TempDir ("render_pdf_png_" + [guid]::NewGuid().ToString("N") + ".py")

$excel = $null
$wb    = $null
$wbTmp = $null

function Release-ComObj($obj) {
    if ($null -ne $obj) {
        try { [void][System.Runtime.Interopservices.Marshal]::ReleaseComObject($obj) } catch {}
    }
}

try {
    $excel = New-Object -ComObject Excel.Application
    $excel.Visible = $false
    $excel.DisplayAlerts = $false
    $excel.ScreenUpdating = $false
    $excel.AskToUpdateLinks = $false

    # Detectar si el libro esta abierto en otra instancia de Excel para no interrumpir al usuario
    $fileLocked = $false
    try {
        $fs = [System.IO.File]::Open($ExcelPath, [System.IO.FileMode]::Open, [System.IO.FileAccess]::ReadWrite, [System.IO.FileShare]::None)
        $fs.Close()
        $fs.Dispose()
    } catch {
        $fileLocked = $true
    }

    $AuditTargetPath = $ExcelPath
    if ($fileLocked) {
        Copy-Item -Path $ExcelPath -Destination $TempAudit -Force
        $AuditTargetPath = $TempAudit
        Write-Warning "El libro Excel esta abierto en otro proceso; se auditara sobre copia espejo temporal."
    }

    # 1) Abrir libro original (o copia espejo si esta bloqueado), recalcular y auditar 0 errores de formula en las 5 hojas
    $wb = $excel.Workbooks.Open($AuditTargetPath, 0, $false)
    $excel.CalculateFullRebuild()

    $sheetsAudit = @()
    $totalFormulaCells = 0
    $totalErrorCells   = 0
    $errorDetails      = @()

    foreach ($ws in $wb.Worksheets) {
        $fCount = 0
        $eCount = 0
        $sheetErrors = @()

        # Contar celdas con formulas (xlCellTypeFormulas = -4123)
        try {
            $fRange = $ws.UsedRange.SpecialCells(-4123)
            $fCount = [int]$fRange.Count
            Release-ComObj $fRange
        } catch {
            $fCount = 0
        }

        # Buscar formulas que devuelvan error (xlCellTypeFormulas = -4123, xlErrors = 16)
        try {
            $errRange = $ws.UsedRange.SpecialCells(-4123, 16)
            $eCount = [int]$errRange.Count
            foreach ($cell in $errRange) {
                $sheetErrors += "$($ws.Name)!$($cell.Address($false,$false))=$($cell.Text)"
                Release-ComObj $cell
            }
            Release-ComObj $errRange
        } catch {
            $eCount = 0
        }

        $totalFormulaCells += $fCount
        $totalErrorCells   += $eCount
        $errorDetails      += $sheetErrors

        $sheetsAudit += [ordered]@{
            hoja           = $ws.Name
            celdas_formula = $fCount
            errores        = $eCount
            graficos       = [int]$ws.ChartObjects().Count
        }
        Release-ComObj $ws
    }

    if ($totalErrorCells -ne 0) {
        throw ("Se detectaron $totalErrorCells errores de formula: " + ($errorDetails -join "; "))
    }

    # 2) Validar valores clave (Value2) directamente calculados por Excel
    $wsEj = $wb.Worksheets.Item("Ejemplo Guia")
    $wsBl = $wb.Worksheets.Item("Backlog Sprint 6")
    $wsBd = $wb.Worksheets.Item("Burndown Sprint 6")
    $wsHi = $wb.Worksheets.Item("Historico Sprints")

    $criticoTxt = "Cr$([char]0x00ED)tico"

    $valoresClave = [ordered]@{
        ejemplo_guia_burn_d1_d3     = [double]$wsEj.Range("C9").Value2
        ejemplo_guia_ritmo          = [double]$wsEj.Range("F8").Value2
        ejemplo_guia_dias_restantes = [double]$wsEj.Range("F9").Value2
        ejemplo_guia_dia_cierre     = [double]$wsEj.Range("F10").Value2
        backlog_compromiso_E10      = [double]$wsBl.Range("E10").Value2
        backlog_alcance_final_F10   = [double]$wsBl.Range("F10").Value2
        backlog_reales_d6_E16       = [double]$wsBl.Range("E16").Value2
        backlog_proyectados_E18     = [double]$wsBl.Range("E18").Value2
        backlog_cumpl_plan_E19      = [math]::Round([double]$wsBl.Range("E19").Value2, 4)
        burndown_compromiso_B6      = [double]$wsBd.Range("B6").Value2
        burndown_umbral_sp_B8       = [math]::Round([double]$wsBd.Range("B8").Value2, 2)
        burndown_ritmo_ideal_B9     = [math]::Round([double]$wsBd.Range("B9").Value2, 2)
        burndown_d6_fecha_text      = [string]$wsBd.Range("B18").Text
        burndown_d6_alcance_D18     = [double]$wsBd.Range("D18").Value2
        burndown_d6_terminados_E18  = [double]$wsBd.Range("E18").Value2
        burndown_d6_restantes_F18   = [double]$wsBd.Range("F18").Value2
        burndown_d6_ideal_G18       = [math]::Round([double]$wsBd.Range("G18").Value2, 2)
        burndown_d6_desviacion_H18  = [math]::Round([double]$wsBd.Range("H18").Value2, 2)
        burndown_d6_semaforo_I18    = [string]$wsBd.Range("I18").Value2
        burndown_d7_desviacion_H19  = [math]::Round([double]$wsBd.Range("H19").Value2, 2)
        burndown_d7_semaforo_I19    = [string]$wsBd.Range("I19").Value2
        burndown_d10_restantes_F22  = [double]$wsBd.Range("F22").Value2
        burndown_burn_rate_G7       = [math]::Round([double]$wsBd.Range("G7").Value2, 2)
        burndown_min_desv_G8        = [math]::Round([double]$wsBd.Range("G8").Value2, 2)
        burndown_max_desv_G9        = [math]::Round([double]$wsBd.Range("G9").Value2, 2)
        burndown_avg_desv_J7        = [math]::Round([double]$wsBd.Range("J7").Value2, 2)
        burndown_dod_pendiente_J9   = [double]$wsBd.Range("J9").Value2
        historico_s5_main_E24       = [double]$wsHi.Range("E24").Value2
        historico_avg_real3_F11     = [math]::Round([double]$wsHi.Range("F11").Value2, 2)
        historico_avg_real2_F12     = [math]::Round([double]$wsHi.Range("F12").Value2, 2)
    }

    # Aserciones estrictas
    $checks = @(
        @{ k = "backlog_compromiso_E10";    exp = 27;       act = $valoresClave.backlog_compromiso_E10 },
        @{ k = "backlog_alcance_final_F10"; exp = 32;       act = $valoresClave.backlog_alcance_final_F10 },
        @{ k = "backlog_reales_d6_E16";     exp = 22;       act = $valoresClave.backlog_reales_d6_E16 },
        @{ k = "burndown_umbral_sp_B8";     exp = 5.4;      act = $valoresClave.burndown_umbral_sp_B8 },
        @{ k = "burndown_ritmo_ideal_B9";   exp = 2.7;      act = $valoresClave.burndown_ritmo_ideal_B9 },
        @{ k = "burndown_d6_fecha_text";    exp = "07/12/2026"; act = $valoresClave.burndown_d6_fecha_text },
        @{ k = "burndown_d6_restantes_F18"; exp = 10;       act = $valoresClave.burndown_d6_restantes_F18 },
        @{ k = "burndown_d6_ideal_G18";     exp = 10.8;     act = $valoresClave.burndown_d6_ideal_G18 },
        @{ k = "burndown_d6_desviacion_H18";exp = -0.8;     act = $valoresClave.burndown_d6_desviacion_H18 },
        @{ k = "burndown_d6_semaforo_I18";  exp = "En ritmo"; act = $valoresClave.burndown_d6_semaforo_I18 },
        @{ k = "burndown_d7_desviacion_H19";exp = 1.9;      act = $valoresClave.burndown_d7_desviacion_H19 },
        @{ k = "burndown_d7_semaforo_I19";  exp = "Atrasado"; act = $valoresClave.burndown_d7_semaforo_I19 },
        @{ k = "burndown_d10_restantes_F22";exp = 0;        act = $valoresClave.burndown_d10_restantes_F22 },
        @{ k = "burndown_burn_rate_G7";     exp = 3.67;     act = $valoresClave.burndown_burn_rate_G7 },
        @{ k = "historico_s5_main_E24";     exp = 31;       act = $valoresClave.historico_s5_main_E24 }
    )
    foreach ($c in $checks) {
        if ($c.act -ne $c.exp) {
            throw "Validacion fallida en $($c.k): esperado=$($c.exp), obtenido=$($c.act)"
        }
    }

    # Guardar libro recalculado con cache oficial de Excel (conserva 100% formulas vivas)
    if (-not $fileLocked) {
        $wb.Save()
    }

    # 3) Exportar hoja "Burndown Sprint 6" a PDF temporal (xlTypePDF = 0)
    $wsBd.ExportAsFixedFormat(0, $TempPdf, 0, $true, $false)

    Release-ComObj $wsEj
    Release-ComObj $wsBl
    Release-ComObj $wsBd
    Release-ComObj $wsHi
    $wb.Close($false)
    Release-ComObj $wb
    $wb = $null

    # 4) Prueba de recalculo dinamico en copia temporal (%TEMP%)
    Copy-Item -Path $ExcelPath -Destination $TempCopy -Force
    $wbTmp = $excel.Workbooks.Open($TempCopy, 0, $false)
    $wsTmp = $wbTmp.Worksheets.Item("Burndown Sprint 6")

    # Escenario A: cambiar cambio de alcance Dia 3 (C15) de 5 a 8 (+3 SP extra -> Atrasado en Dia 6)
    $wsTmp.Range("C15").Value2 = 8
    $excel.CalculateFullRebuild()
    $escA = [ordered]@{
        cambio_dia3_C15 = [double]$wsTmp.Range("C15").Value2
        alcance_d6_D18  = [double]$wsTmp.Range("D18").Value2
        restantes_d6_F18= [double]$wsTmp.Range("F18").Value2
        desv_d6_H18     = [math]::Round([double]$wsTmp.Range("H18").Value2, 2)
        semaforo_d6_I18 = [string]$wsTmp.Range("I18").Value2
    }
    if ($escA.alcance_d6_D18 -ne 35 -or $escA.restantes_d6_F18 -ne 13 -or $escA.desv_d6_H18 -ne 2.2 -or $escA.semaforo_d6_I18 -ne "Atrasado") {
        throw "Prueba dinamica A fallo: $($escA | ConvertTo-Json -Compress)"
    }

    # Escenario B: cambiar C15 a 12 (+7 SP extra -> desv +6.2 > 5.4 -> Critico en Dia 6)
    $wsTmp.Range("C15").Value2 = 12
    $excel.CalculateFullRebuild()
    $escB = [ordered]@{
        cambio_dia3_C15 = [double]$wsTmp.Range("C15").Value2
        alcance_d6_D18  = [double]$wsTmp.Range("D18").Value2
        restantes_d6_F18= [double]$wsTmp.Range("F18").Value2
        desv_d6_H18     = [math]::Round([double]$wsTmp.Range("H18").Value2, 2)
        semaforo_d6_I18 = [string]$wsTmp.Range("I18").Value2
    }
    if ($escB.desv_d6_H18 -ne 6.2 -or $escB.semaforo_d6_I18 -ne $criticoTxt) {
        throw "Prueba dinamica B fallo: $($escB | ConvertTo-Json -Compress)"
    }

    Release-ComObj $wsTmp
    $wbTmp.Close($false)
    Release-ComObj $wbTmp
    $wbTmp = $null

    $excel.Quit()
    Release-ComObj $excel
    $excel = $null

    # 5) Renderizar PDF exportado a PNG de alta nitidez (400 DPI) con recorte ultra ajustado de margenes blancos
    $pyRender = @'
import sys
from pathlib import Path
import pymupdf
from PIL import Image, ImageChops

pdf_path = Path(sys.argv[1])
png_path = Path(sys.argv[2])
png_path.parent.mkdir(parents=True, exist_ok=True)

doc = pymupdf.open(str(pdf_path))
page = doc[0]
pix = page.get_pixmap(dpi=400, alpha=False)
img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
doc.close()

# Recorte ultra ajustado de margenes blancos excedentes dejando solo un margen limpio de 20px
bg = Image.new("RGB", img.size, (255, 255, 255))
diff = ImageChops.difference(img, bg)
mask = diff.convert("L").point(lambda v: 255 if v > 3 else 0)
bbox = mask.getbbox()
if bbox:
    cropped = img.crop(bbox)
    pad = 20
    canvas = Image.new("RGB", (cropped.width + 2 * pad, cropped.height + 2 * pad), (255, 255, 255))
    canvas.paste(cropped, (pad, pad))
    img = canvas

img.save(str(png_path), format="PNG", optimize=True, dpi=(400, 400))
print(f"PNG_SIZE={img.width}x{img.height}")
'@

    Set-Content -Path $TempPy -Value $pyRender -Encoding UTF8
    $renderOut = & $PythonExe $TempPy $TempPdf $ImgOutPath
    if ($LASTEXITCODE -ne 0) {
        throw "Error renderizando PNG desde PDF con pymupdf: $renderOut"
    }

    # 6) Guardar resumen JSON de auditoria
    $report = [ordered]@{
        timestamp_utc        = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
        archivo_excel        = $ExcelPath
        imagen_exportada     = $ImgOutPath
        imagen_dimensiones   = ($renderOut -join " ").Trim()
        hojas_auditadas      = $sheetsAudit
        total_celdas_formula = $totalFormulaCells
        total_errores        = $totalErrorCells
        valores_clave        = $valoresClave
        prueba_recalculo_dinamico = [ordered]@{
            escenario_A_atrasado = $escA
            escenario_B_critico  = $escB
            estado               = "OK"
        }
        estado_global        = "APROBADO"
    }
    $report | ConvertTo-Json -Depth 6 | Set-Content -Path $JsonOutPath -Encoding UTF8

    Write-Host "OK AUDITORIA EXCEL COM COMPLETADA (0 errores en $totalFormulaCells formulas)."
    Write-Host "OK PNG generado: $ImgOutPath ($($report.imagen_dimensiones))"
    Write-Host "OK JSON guardado: $JsonOutPath"
}
finally {
    if ($null -ne $wbTmp) { try { $wbTmp.Close($false) } catch {}; Release-ComObj $wbTmp }
    if ($null -ne $wb)    { try { $wb.Close($false) } catch {}; Release-ComObj $wb }
    if ($null -ne $excel) { try { $excel.Quit() } catch {}; Release-ComObj $excel }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()

    if (Test-Path $TempPdf)   { Remove-Item -Path $TempPdf -Force -ErrorAction SilentlyContinue }
    if (Test-Path $TempAudit) { Remove-Item -Path $TempAudit -Force -ErrorAction SilentlyContinue }
    if (Test-Path $TempCopy)  { Remove-Item -Path $TempCopy -Force -ErrorAction SilentlyContinue }
    if (Test-Path $TempPy)    { Remove-Item -Path $TempPy -Force -ErrorAction SilentlyContinue }
}
