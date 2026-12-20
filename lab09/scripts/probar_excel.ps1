param(
    [string]$Ruta = (Join-Path $PSScriptRoot '..\matriz\Matriz_de_Riesgos_SIGC_CUSCO.xlsx')
)

$ErrorActionPreference = 'Stop'
$Ruta = [IO.Path]::GetFullPath($Ruta)
$Temporal = Join-Path $env:LOCALAPPDATA 'Temp\opencode\lab09-pruebas-excel'
New-Item -ItemType Directory -Force -Path $Temporal | Out-Null
$Copia = Join-Path $Temporal 'prueba_formulas.xlsx'
$Excel = $null
$Libro = $null
$Prueba = $null
$Resultados = [Collections.Generic.List[string]]::new()
$Critico = "Cr$([char]0x00ED)tico"

function Comprobar($Hoja, [string]$Celda, $Esperado, [string]$Nombre) {
    $Valor = $Hoja.Range($Celda).Value2
    if ([string]$Valor -ne [string]$Esperado) {
        throw "$Nombre - $Celda esperado=$Esperado obtenido=$Valor"
    }
    $Resultados.Add($Nombre)
}

try {
    $Excel = New-Object -ComObject Excel.Application
    $Excel.Visible = $false
    $Excel.DisplayAlerts = $false
    $Excel.AskToUpdateLinks = $false
    $Excel.AutomationSecurity = 3
    $Libro = $Excel.Workbooks.Open($Ruta, 0, $false)
    $Excel.Calculation = -4105
    $Excel.CalculateFullRebuild()
    $Matriz = $Libro.Worksheets.Item('Matriz')
    $Resumen = $Libro.Worksheets.Item('Resumen')
    Comprobar $Matriz 'F6' 12 'Puntaje inicial'
    Comprobar $Matriz 'G6' 'Alto' 'Nivel inicial'
    Comprobar $Resumen 'B10' 22 'Total inicial'
    Comprobar $Resumen 'K7' 0 'Sin valoraciones iniciales pendientes'
    Comprobar $Resumen 'K8' 0 'Sin objetivos pendientes'
    $Errores = @()
    foreach ($Hoja in $Libro.Worksheets) {
        $Celdas = $null
        try { $Celdas = $Hoja.UsedRange.SpecialCells(-4123, 16) } catch {
            if ($_.Exception.HResult -ne -2146827284) { throw }
        }
        if ($null -ne $Celdas) { $Errores += $Hoja.Name }
    }
    if ($Errores.Count -gt 0) { throw ('Errores de formula: ' + ($Errores -join ', ')) }
    $Resultados.Add('Todas las formulas sin errores de Excel')
    $Resumen.Activate()
    $Libro.Save()
    $Libro.Close($false)
    $Libro = $null

    Copy-Item -LiteralPath $Ruta -Destination $Copia -Force
    $Prueba = $Excel.Workbooks.Open($Copia, 0, $false)
    $Excel.Calculation = -4105
    $Matriz = $Prueba.Worksheets.Item('Matriz')
    $Seguimiento = $Prueba.Worksheets.Item('Seguimiento')
    $Resumen = $Prueba.Worksheets.Item('Resumen')
    $Indicadores = $Prueba.Worksheets.Item('Indicadores')

    $Matriz.Range('D6').Value2 = [double]5
    $Matriz.Range('E6').Value2 = [double]5
    Comprobar $Matriz 'F6' 25 'Recalculo automatico al cambiar P e I'
    Comprobar $Matriz 'G6' $Critico 'Cambio automatico de nivel'
    Comprobar $Resumen 'B9' 8 'Resumen actualizado entre hojas'
    [void]$Matriz.Range('D6').ClearContents()
    Comprobar $Matriz 'F6' '' 'Entrada vacia no produce cero'
    Comprobar $Matriz 'G6' '' 'Entrada vacia no se clasifica como Bajo'
    Comprobar $Resumen 'K7' 1 'Resumen detecta pendiente'
    Comprobar $Resumen 'B10' 21 'Resumen excluye valoracion incompleta'
    $Matriz.Range('D6').Value2 = [double]6
    Comprobar $Matriz 'F6' 'Revisar' 'Valor fuera de rango'
    $Matriz.Range('D6').Value2 = [double]1.5
    Comprobar $Matriz 'G6' 'Revisar' 'Valor decimal no permitido'
    $Matriz.Range('D6').Value2 = 'texto'
    Comprobar $Matriz 'G6' '' 'Texto no se clasifica como nivel Bajo'
    $Matriz.Range('D6').Value2 = [double]1
    $Matriz.Range('E6').Value2 = [double]1
    Comprobar $Matriz 'F6' 1 'Limite inferior'
    Comprobar $Matriz 'G6' 'Bajo' 'Nivel Bajo con datos validos'

    $Seguimiento.Range('E6').Value2 = [double]5
    $Seguimiento.Range('F6').Value2 = [double]5
    Comprobar $Seguimiento 'G6' 25 'Recalculo residual'
    Comprobar $Seguimiento 'H6' $Critico 'Nivel residual'
    [void]$Seguimiento.Range('E6').ClearContents()
    Comprobar $Seguimiento 'H6' '' 'Residual incompleto sin falsa clasificacion'
    Comprobar $Resumen 'K8' 1 'Resumen detecta objetivo incompleto'

    $Indicadores.Range('G6').Value2 = [double]0
    $Indicadores.Range('H6').Value2 = [double]0
    Comprobar $Indicadores 'I6' 0 'Medicion cero es valida'
    $Indicadores.Range('G6').Value2 = [double]80
    $Indicadores.Range('H6').Value2 = [double]90
    Comprobar $Indicadores 'I6' 10 'Diferencia de indicadores'
    Comprobar $Indicadores 'J6' 'Registrado' 'Indicador completo'
    [void]$Indicadores.Range('G6').ClearContents()
    Comprobar $Indicadores 'I6' '' 'Medicion incompleta no produce diferencia'
    Comprobar $Indicadores 'J6' 'Incompleto' 'Aviso de medicion incompleta'
    [void]$Indicadores.Range('H6').ClearContents()
    Comprobar $Indicadores 'J6' 'Sin medir' 'Indicador sin medicion'
    $Version = $Excel.Version
    $Prueba.Close($false)
    $Prueba = $null
    $Reporte = @{ motor = "Microsoft Excel $Version"; pruebas = $Resultados.Count; resultados = $Resultados }
    $Reporte | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 (Join-Path $Temporal 'resultado.json')
    Write-Output ("Microsoft Excel $Version - " + $Resultados.Count + ' comprobaciones correctas.')
    Write-Output ('Reporte interno: ' + (Join-Path $Temporal 'resultado.json'))
} finally {
    if ($null -ne $Prueba) { $Prueba.Close($false) }
    if ($null -ne $Libro) { $Libro.Close($false) }
    if ($null -ne $Excel) {
        $Excel.Quit()
        [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($Excel)
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
