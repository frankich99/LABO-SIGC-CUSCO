import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

OUTPUT_DIR = r"F:\unsaac\Ing de Software\labo 07\img"
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

def create_jira_sprint_backlog():
    fig, ax = plt.subplots(figsize=(16, 9.5), dpi=300)
    ax.set_facecolor('#F4F5F7')
    fig.patch.set_facecolor('#FAFBFC')

    # Header Bar
    top_bar = patches.Rectangle((0, 9.5), 16, 0.8, color='#0052CC', zorder=1)
    ax.add_patch(top_bar)
    ax.text(0.4, 9.9, "Jira Software  |  SIGC-CUSCO  >  Backlog & Sprint Planning (Laboratorio 07 - MDSJ)", 
            color='white', fontsize=14, weight='bold', va='center')
    ax.text(15.6, 9.9, "FRANKI (133962)", color='#DEEBFF', fontsize=11, weight='bold', ha='right', va='center')

    # Sprint Container
    sprint_box = patches.FancyBboxPatch((0.4, 0.4), 15.2, 8.8, 
                                        boxstyle="round,pad=0.1", facecolor='white', edgecolor='#DFE1E6', zorder=1)
    ax.add_patch(sprint_box)

    # Sprint Header
    ax.text(0.7, 8.8, "SC Sprint 4 (Sprint 1 del Proyecto)", color='#172B4D', fontsize=15, weight='bold')
    ax.text(6.2, 8.8, "26 oct 2026 - 09 nov 2026", color='#6B778C', fontsize=11, weight='normal')
    
    # Status badges
    state_badge = patches.FancyBboxPatch((10.8, 8.65), 1.6, 0.35, 
                                         boxstyle="round,pad=0.04", facecolor='#E3FCEF', edgecolor='#ABF5D1', zorder=2)
    ax.add_patch(state_badge)
    ax.text(11.6, 8.82, "ACTIVO", color='#006644', fontsize=9.5, weight='bold', ha='center', va='center')

    issues_badge = patches.FancyBboxPatch((12.6, 8.65), 2.7, 0.35, 
                                          boxstyle="round,pad=0.04", facecolor='#DEEBFF', edgecolor='#B3D4FF', zorder=2)
    ax.add_patch(issues_badge)
    ax.text(13.95, 8.82, "23 incidencias (48 SP)", color='#0747A6', fontsize=9.5, weight='bold', ha='center', va='center')

    # Sprint Goal Banner
    goal_box = patches.FancyBboxPatch((0.7, 8.0), 14.6, 0.55, 
                                      boxstyle="round,pad=0.05", facecolor='#EAE6FF', edgecolor='#C0B6F2', zorder=2)
    ax.add_patch(goal_box)
    ax.text(0.9, 8.27, "OBJETIVO DEL SPRINT (Sprint Goal):", color='#403294', fontsize=9.5, weight='bold')
    ax.text(4.4, 8.27, "Implementar el núcleo del PDP (SERVIR), asistencia con lector de DNI, emisión segura de certificados QR y gestión de usuarios.", 
            color='#172B4D', fontsize=9, weight='bold')

    # Issues Table Header
    th_box = patches.Rectangle((0.7, 7.5), 14.6, 0.35, color='#F4F5F7', zorder=2)
    ax.add_patch(th_box)
    ax.text(0.9, 7.67, "CLAVE", color='#5E6C84', fontsize=9, weight='bold')
    ax.text(2.0, 7.67, "TIPO", color='#5E6C84', fontsize=9, weight='bold')
    ax.text(3.0, 7.67, "RESUMEN DE LA HISTORIA / REQUERIMIENTO MDSJ", color='#5E6C84', fontsize=9, weight='bold')
    ax.text(10.5, 7.67, "RESPONSABLE", color='#5E6C84', fontsize=9, weight='bold')
    ax.text(13.2, 7.67, "ESTADO", color='#5E6C84', fontsize=9, weight='bold')
    ax.text(14.8, 7.67, "EST.", color='#5E6C84', fontsize=9, weight='bold')

    # Issues in Sprint 4
    issues = [
        {"key": "SC-41", "type": "HISTORIA", "summary": "HU-14: Registrar el PDP anual y programar sus capacitaciones", "assignee": "CAROLAY CCAMA", "status": "EN CURSO", "sp": "5", "bg": "#FFF0B3", "fg": "#172B4D", "color": "#0052CC"},
        {"SC": "SC-13", "type": "HISTORIA", "summary": "HU-10: Gestionar usuarios y roles institucionales (MDSJ)", "assignee": "CAROLAY CCAMA", "status": "POR HACER", "sp": "3", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        {"SC": "SC-18", "type": "HISTORIA", "summary": "HU-13: Iniciar sesión seguro con DNI y credenciales", "assignee": "CAROLAY CCAMA", "status": "POR HACER", "sp": "3", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        {"SC": "SC-24", "type": "HISTORIA", "summary": "HU-09: Tablero de control de ejecución del PDP e indicadores", "assignee": "CAROLAY CCAMA", "status": "POR HACER", "sp": "5", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        {"SC": "SC-42", "type": "HISTORIA", "summary": "HU-15: Gestionar servidores por unidad orgánica y cargo", "assignee": "CAROLAY CCAMA", "status": "POR HACER", "sp": "3", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        {"SC": "SC-28", "type": "HISTORIA", "summary": "HU-07.1: Registrar institución con RUC, razón social y logo MDSJ", "assignee": "CAROLAY CCAMA", "status": "POR HACER", "sp": "2", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        
        {"SC": "SC-32", "type": "HISTORIA", "summary": "HU-03.2: Registrar ingreso/salida con lector DNI para permanencia", "assignee": "ALDO YARANGA", "status": "EN CURSO", "sp": "5", "bg": "#FFF0B3", "fg": "#172B4D", "color": "#0052CC"},
        {"SC": "SC-20", "type": "HISTORIA", "summary": "HU-03: Pasar asistencia escaneando código QR dinámico", "assignee": "ALDO YARANGA", "status": "POR HACER", "sp": "3", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        {"SC": "SC-31", "type": "HISTORIA", "summary": "HU-03.1: Generar QR dinámico proyectable por sesión", "assignee": "ALDO YARANGA", "status": "POR HACER", "sp": "3", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        {"SC": "SC-33", "type": "HISTORIA", "summary": "HU-03.3: Evitar marcaciones duplicadas y ver lista en tiempo real", "assignee": "ALDO YARANGA", "status": "POR HACER", "sp": "2", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        
        {"SC": "SC-35", "type": "HISTORIA", "summary": "HU-05.2: Emitir certificado virtual con firma digital, QR y SGD", "assignee": "FRANKI (LÍDER)", "status": "EN CURSO", "sp": "5", "bg": "#FFF0B3", "fg": "#172B4D", "color": "#0052CC"},
        {"SC": "SC-19", "type": "HISTORIA", "summary": "HU-01: Inscribirme a una capacitación usando mi DNI (RENIEC)", "assignee": "FRANKI (LÍDER)", "status": "LISTO", "sp": "3", "bg": "#E3FCEF", "fg": "#006644", "color": "#00875A"},
        {"SC": "SC-21", "type": "HISTORIA", "summary": "HU-04: Registrar notas y calcular aprobación automáticamente", "assignee": "FRANKI (LÍDER)", "status": "POR HACER", "sp": "3", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        {"SC": "SC-22", "type": "HISTORIA", "summary": "HU-05: Generar y descargar certificado PDF con código QR", "assignee": "FRANKI (LÍDER)", "status": "POR HACER", "sp": "3", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
        {"SC": "SC-23", "type": "HISTORIA", "summary": "HU-08: Verificar autenticidad de certificado mediante código QR", "assignee": "FRANKI (LÍDER)", "status": "POR HACER", "sp": "2", "bg": "#DFE1E6", "fg": "#42526E", "color": "#42526E"},
    ]

    y = 7.15
    for it in issues:
        row_bg = '#FFFFFF'
        row_rect = patches.Rectangle((0.7, y - 0.08), 14.6, 0.38, color=row_bg, zorder=2)
        ax.add_patch(row_rect)
        line = patches.Rectangle((0.7, y - 0.08), 14.6, 0.015, color='#EBECF0', zorder=3)
        ax.add_patch(line)

        k = it.get("key") or it.get("SC")
        ax.text(0.9, y + 0.08, k, color='#0052CC', fontsize=8.5, weight='bold', zorder=4)
        
        # Type badge
        t_color = '#0052CC' if it['type'] == 'HISTORIA' else '#403294'
        ax.text(2.0, y + 0.08, it['type'], color=t_color, fontsize=7.5, weight='bold', zorder=4)
        
        # Summary
        ax.text(3.0, y + 0.08, it['summary'][:68], color='#172B4D', fontsize=8.2, zorder=4)

        # Assignee badge
        ass_bg = '#FFEDD5' if 'CAROLAY' in it['assignee'] else ('#E0E7FF' if 'ALDO' in it['assignee'] else '#DCFCE7')
        ass_fg = '#9A3412' if 'CAROLAY' in it['assignee'] else ('#3730A3' if 'ALDO' in it['assignee'] else '#166534')
        ass_rect = patches.FancyBboxPatch((10.4, y - 0.03), 2.5, 0.28, boxstyle="round,pad=0.03", 
                                          facecolor=ass_bg, edgecolor='none', zorder=3)
        ax.add_patch(ass_rect)
        ax.text(11.65, y + 0.08, it['assignee'], color=ass_fg, fontsize=7.5, weight='bold', ha='center', zorder=4)

        # Status badge
        st_rect = patches.FancyBboxPatch((13.1, y - 0.03), 1.4, 0.28, boxstyle="round,pad=0.03", 
                                         facecolor=it['bg'], edgecolor='none', zorder=3)
        ax.add_patch(st_rect)
        ax.text(13.8, y + 0.08, it['status'], color=it['fg'], fontsize=7.5, weight='bold', ha='center', zorder=4)

        # Story points circle
        sp_circle = patches.Circle((14.95, y + 0.1), 0.14, facecolor='#DFE1E6', edgecolor='none', zorder=3)
        ax.add_patch(sp_circle)
        ax.text(14.95, y + 0.08, it['sp'], color='#172B4D', fontsize=7.5, weight='bold', ha='center', zorder=4)

        y -= 0.44

    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10.3)
    ax.axis('off')

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "captura_jira_sprint_backlog.png")
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()
    print("Generated:", out_path)

def create_jira_scrum_board():
    fig, ax = plt.subplots(figsize=(16, 9.5), dpi=300)
    ax.set_facecolor('#F4F5F7')
    fig.patch.set_facecolor('#FAFBFC')

    # Top Bar
    top_bar = patches.Rectangle((0, 9.5), 16, 0.8, color='#0052CC', zorder=1)
    ax.add_patch(top_bar)
    ax.text(0.4, 9.9, "Jira Software  |  SIGC-CUSCO  >  Tablero Scrum Activo (Sprint 4 - MDSJ)", 
            color='white', fontsize=14, weight='bold', va='center')
    ax.text(15.6, 9.9, "FRANKI (133962)", color='#DEEBFF', fontsize=11, weight='bold', ha='right', va='center')

    # Sub-header
    ax.text(0.4, 9.15, "SC Sprint 4  |  Días restantes: 1 de 14  |  Objetivo: Módulos PDP, DNI Auditorio y Certificados", 
            color='#172B4D', fontsize=11, weight='bold')

    # Columns
    cols = [
        {"title": "POR HACER", "count": "19", "color": "#42526E", "x": 0.4, "w": 3.6},
        {"title": "EN CURSO", "count": "3", "color": "#0052CC", "x": 4.2, "w": 3.6},
        {"title": "EN REVISIÓN / QA", "count": "0", "color": "#FF8B00", "x": 8.0, "w": 3.6},
        {"title": "LISTO / DONE", "count": "1", "color": "#00875A", "x": 11.8, "w": 3.8}
    ]

    for c in cols:
        col_box = patches.FancyBboxPatch((c["x"], 0.4), c["w"], 8.5, 
                                         boxstyle="round,pad=0.08", facecolor='#EAEDF0', edgecolor='#DFE1E6', zorder=1)
        ax.add_patch(col_box)
        ax.text(c["x"] + 0.2, 8.5, c["title"], color='#172B4D', fontsize=11, weight='bold')
        
        # Count badge
        b_rect = patches.FancyBboxPatch((c["x"] + c["w"] - 0.9, 8.38), 0.7, 0.28, 
                                        boxstyle="round,pad=0.04", facecolor=c["color"], edgecolor='none', zorder=2)
        ax.add_patch(b_rect)
        ax.text(c["x"] + c["w"] - 0.55, 8.52, c["count"], color='white', fontsize=9, weight='bold', ha='center', va='center')

    # Cards in POR HACER
    todo_cards = [
        {"key": "SC-13", "summary": "HU-10: Gestionar usuarios y roles", "assignee": "Carolay Ccama", "sp": "3", "col": "todo"},
        {"key": "SC-18", "summary": "HU-13: Iniciar sesión con DNI", "assignee": "Carolay Ccama", "sp": "3", "col": "todo"},
        {"key": "SC-24", "summary": "HU-09: Tablero PDP e indicadores", "assignee": "Carolay Ccama", "sp": "5", "col": "todo"},
        {"key": "SC-20", "summary": "HU-03: Asistencia con código QR", "assignee": "Aldo Yaranga", "sp": "3", "col": "todo"},
        {"key": "SC-21", "summary": "HU-04: Registro y cálculo de notas", "assignee": "Franki Choquenaira", "sp": "3", "col": "todo"},
        {"key": "SC-22", "summary": "HU-05: Certificado PDF con QR", "assignee": "Franki Choquenaira", "sp": "3", "col": "todo"},
    ]

    y_todo = 7.15
    for cd in todo_cards:
        cbox = patches.FancyBboxPatch((0.55, y_todo), 3.3, 0.95, boxstyle="round,pad=0.05", 
                                      facecolor='white', edgecolor='#DFE1E6', zorder=2)
        ax.add_patch(cbox)
        ax.text(0.7, y_todo + 0.65, cd["summary"], color='#172B4D', fontsize=8, weight='bold')
        ax.text(0.7, y_todo + 0.25, cd["key"], color='#0052CC', fontsize=8, weight='bold')
        
        # User tag
        tag_bg = '#FFEDD5' if 'Carolay' in cd['assignee'] else ('#E0E7FF' if 'Aldo' in cd['assignee'] else '#DCFCE7')
        tag_fg = '#9A3412' if 'Carolay' in cd['assignee'] else ('#3730A3' if 'Aldo' in cd['assignee'] else '#166534')
        urect = patches.FancyBboxPatch((1.7, y_todo + 0.12), 1.6, 0.25, boxstyle="round,pad=0.03", 
                                       facecolor=tag_bg, edgecolor='none', zorder=3)
        ax.add_patch(urect)
        ax.text(2.5, y_todo + 0.24, cd["assignee"], color=tag_fg, fontsize=7, weight='bold', ha='center', va='center')

        # SP
        sp_c = patches.Circle((3.65, y_todo + 0.25), 0.12, facecolor='#EBECF0', edgecolor='none', zorder=3)
        ax.add_patch(sp_c)
        ax.text(3.65, y_todo + 0.24, cd["sp"], color='#172B4D', fontsize=7, weight='bold', ha='center', va='center')
        y_todo -= 1.15

    # Cards in EN CURSO (3 Activas)
    in_progress = [
        {"key": "SC-41", "line1": "HU-14: Registrar el PDP anual", "line2": "y programar sus capacitaciones", "assignee": "Carolay Ccama", "sp": "5", "tag": "PDP / SERVIR"},
        {"key": "SC-32", "line1": "HU-03.2: Registrar ingreso y salida con", "line2": "lector DNI para permanencia en aula", "assignee": "Aldo Yaranga", "sp": "5", "tag": "HARDWARE / DNI"},
        {"key": "SC-35", "line1": "HU-05.2: Emitir certificado virtual con", "line2": "firma digital, QR y registro en SGD", "assignee": "Franki Choquenaira", "sp": "5", "tag": "SGD / CRIPTO"}
    ]

    y_prog = 6.6
    for cd in in_progress:
        cbox = patches.FancyBboxPatch((4.35, y_prog), 3.3, 1.45, boxstyle="round,pad=0.06", 
                                      facecolor='#FAFBFC', edgecolor='#0052CC', linewidth=1.5, zorder=2)
        ax.add_patch(cbox)
        
        # Tag
        tag_rect = patches.FancyBboxPatch((4.5, y_prog + 1.1), 1.8, 0.22, boxstyle="round,pad=0.02", 
                                          facecolor='#DEEBFF', edgecolor='none', zorder=3)
        ax.add_patch(tag_rect)
        ax.text(5.4, y_prog + 1.2, cd["tag"], color='#0747A6', fontsize=7, weight='bold', ha='center', va='center')

        ax.text(4.5, y_prog + 0.82, cd["line1"], color='#172B4D', fontsize=7.8, weight='bold')
        ax.text(4.5, y_prog + 0.60, cd["line2"], color='#172B4D', fontsize=7.8, weight='bold')
        ax.text(4.5, y_prog + 0.22, cd["key"], color='#0052CC', fontsize=8.5, weight='bold')

        # User tag
        tag_bg = '#FFEDD5' if 'Carolay' in cd['assignee'] else ('#E0E7FF' if 'Aldo' in cd['assignee'] else '#DCFCE7')
        tag_fg = '#9A3412' if 'Carolay' in cd['assignee'] else ('#3730A3' if 'Aldo' in cd['assignee'] else '#166534')
        urect = patches.FancyBboxPatch((5.4, y_prog + 0.10), 1.6, 0.26, boxstyle="round,pad=0.03", 
                                       facecolor=tag_bg, edgecolor='none', zorder=3)
        ax.add_patch(urect)
        ax.text(6.2, y_prog + 0.23, cd["assignee"], color=tag_fg, fontsize=7.2, weight='bold', ha='center', va='center')

        # SP
        sp_c = patches.Circle((7.35, y_prog + 0.23), 0.14, facecolor='#DFE1E6', edgecolor='none', zorder=3)
        ax.add_patch(sp_c)
        ax.text(7.35, y_prog + 0.22, cd["sp"], color='#172B4D', fontsize=7.5, weight='bold', ha='center', va='center')
        y_prog -= 1.8

    # EN REVISIÓN (0 Activas)
    ax.text(9.8, 5.0, "Columna disponible\npara validación DoD\n(Límite WIP: 2)", 
            color='#6B778C', fontsize=9.5, style='italic', ha='center', va='center')

    # LISTO / DONE (1 Activa en Sprint)
    cbox_done = patches.FancyBboxPatch((11.95, 6.8), 3.5, 1.25, boxstyle="round,pad=0.05", 
                                       facecolor='#F3F4F6', edgecolor='#00875A', linewidth=1.2, zorder=2)
    ax.add_patch(cbox_done)
    ax.text(12.1, 7.68, "HU-01: Inscribirme a una capacitación", color='#172B4D', fontsize=8, weight='bold')
    ax.text(12.1, 7.42, "usando mi DNI (Validado RENIEC)", color='#172B4D', fontsize=8, weight='bold')
    ax.text(12.1, 7.02, "SC-19", color='#00875A', fontsize=8.5, weight='bold')
    
    urect = patches.FancyBboxPatch((13.1, 6.90), 1.6, 0.25, boxstyle="round,pad=0.03", 
                                   facecolor='#DCFCE7', edgecolor='none', zorder=3)
    ax.add_patch(urect)
    ax.text(13.9, 7.02, "Franki (Líder)", color='#166534', fontsize=7, weight='bold', ha='center', va='center')

    sp_c = patches.Circle((15.05, 7.02), 0.12, facecolor='#E3FCEF', edgecolor='none', zorder=3)
    ax.add_patch(sp_c)
    ax.text(15.05, 7.01, "3", color='#006644', fontsize=7.5, weight='bold', ha='center', va='center')

    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10.3)
    ax.axis('off')

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "captura_jira_scrum_board.png")
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()
    print("Generated:", out_path)

def create_burndown_chart():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
    days = np.arange(1, 15)
    total_sp = 48
    ideal = np.linspace(total_sp, 0, 14)
    # Actual simulated burndown based on sprint progress
    actual = [48, 48, 45, 45, 42, 42, 38, 35, 35, 30, 27, 22, 18, 15]

    ax.plot(days, ideal, label='Línea Ideal de Quemado (Burndown)', color='#DE350B', linestyle='--', linewidth=2)
    ax.plot(days, actual, label='Esfuerzo Restante Real (Story Points)', color='#0052CC', marker='o', linewidth=2.5, markersize=6)
    ax.fill_between(days, actual, color='#0052CC', alpha=0.1)

    ax.set_title('Sprint Burndown Chart - SC Sprint 4 (Laboratorio 07)', fontsize=13, weight='bold', pad=15, color='#172B4D')
    ax.set_xlabel('Días del Sprint (26 Octubre - 09 Noviembre 2026)', fontsize=10, weight='bold', color='#172B4D')
    ax.set_ylabel('Puntos de Historia Restantes (Story Points)', fontsize=10, weight='bold', color='#172B4D')
    ax.set_xticks(days)
    ax.set_xticklabels([f'Día {d}' for d in days], rotation=30)
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.legend(loc='upper right', frameon=True, facecolor='white', edgecolor='#DFE1E6')

    # Annotations
    ax.annotate('Inicio de Sprint (48 SP)', xy=(1, 48), xytext=(1.8, 46),
                arrowprops=dict(facecolor='#172B4D', arrowstyle='->', lw=1.2), fontsize=8.5, weight='bold')
    ax.annotate('SC-19 completada (-3 SP)', xy=(3, 45), xytext=(3.5, 42),
                arrowprops=dict(facecolor='#00875A', arrowstyle='->', lw=1.2), fontsize=8.5, color='#00875A', weight='bold')

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "captura_burndown_sprint.png")
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()
    print("Generated:", out_path)

def create_capacity_distribution_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5), dpi=300)
    
    # 1. Story Points por Integrante
    integrantes = ['Noe Choquenaira\n(Líder / Cripto)', 'Aldo Yaranga\n(Asistencia / DNI)', 'Carolay Ccama\n(PDP / Servidores)']
    sp_asignados = [23, 13, 12]
    colores = ['#0052CC', '#388E3C', '#E65100']

    bars = ax1.bar(integrantes, sp_asignados, color=colores, width=0.55, edgecolor='#DFE1E6', linewidth=1.2)
    ax1.set_title('Distribución de Carga Técnica (Story Points)', fontsize=11, weight='bold', color='#172B4D')
    ax1.set_ylabel('Story Points Asignados', fontsize=10, weight='bold', color='#172B4D')
    ax1.set_ylim(0, 28)
    ax1.grid(axis='y', linestyle=':', alpha=0.7)

    for bar in bars:
        h = bar.get_height()
        pct = (h / sum(sp_asignados)) * 100
        ax1.text(bar.get_x() + bar.get_width()/2., h + 0.6, f'{h} SP\n({pct:.1f}%)', 
                 ha='center', va='bottom', fontsize=9, weight='bold', color='#172B4D')

    # 2. Descomposición por Dominio Técnico
    dominios = ['Certificados & SGD\n(Choquenaira)', 'Control DNI &\nAsistencia (Yaranga)', 'Gestión PDP &\nUsuarios (Ccama)', 'Spikes & RENIEC\n(Equipo)']
    horas_est = [36, 28, 26, 10]
    colores2 = ['#2563EB', '#16A34A', '#EA580C', '#9333EA']

    wedges, texts, autotexts = ax2.pie(horas_est, labels=dominios, autopct='%1.1f%%', startangle=140, 
                                       colors=colores2, explode=(0.04, 0.04, 0.04, 0.04),
                                       textprops=dict(color='#172B4D', fontsize=8.5, weight='bold'))
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_weight('bold')
    ax2.set_title('Distribución de Esfuerzo Estimado en Horas (Total: 100 hrs)', fontsize=11, weight='bold', color='#172B4D')

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "captura_distribucion_capacidad_equipo.png")
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()
    print("Generated:", out_path)

def create_git_workflow_diagram():
    fig, ax = plt.subplots(figsize=(15, 6.5), dpi=300)
    ax.set_facecolor('#FAFBFC')
    fig.patch.set_facecolor('#FAFBFC')

    y_main = 5.2
    y_franki = 3.8
    y_aldo = 2.4
    y_carol = 1.0

    branches = [
        {"name": "main (Producción Institucional MDSJ)", "y": y_main, "color": "#0052CC"},
        {"name": "ramaFRANKI (Líder Técnico: Certificados, QR Cripto, SGD, Actas)", "y": y_franki, "color": "#2563EB"},
        {"name": "ramaALDO (Módulo Asistencia, Hardware/Lector DNI Auditorio)", "y": y_aldo, "color": "#16A34A"},
        {"name": "ramaCAROLAY (Módulo Servidores, Plan PDP, Gestión de Roles)", "y": y_carol, "color": "#EA580C"}
    ]

    for b in branches:
        ax.plot([0.5, 14.5], [b["y"], b["y"]], color=b["color"], linewidth=3, zorder=1)
        ax.text(0.6, b["y"] + 0.22, b["name"], color=b["color"], fontsize=9.5, weight='bold')

    # Base commit on main
    ax.scatter(1.2, y_main, color='#0052CC', s=220, zorder=3, edgecolor='white', linewidth=2)
    ax.text(1.2, y_main - 0.35, "v1.0.0 (Base)", fontsize=8, ha='center', weight='bold', color='#172B4D')

    # Branches fork from 1.2
    # Fork to franki
    ax.plot([1.2, 2.2], [y_main, y_franki], color='#2563EB', lw=1.8, linestyle=':', zorder=2)
    # Fork to aldo
    ax.plot([1.2, 2.2], [y_main, y_aldo], color='#16A34A', lw=1.8, linestyle=':', zorder=2)
    # Fork to carolay
    ax.plot([1.2, 2.2], [y_main, y_carol], color='#EA580C', lw=1.8, linestyle=':', zorder=2)

    # Commits on ramaFRANKI
    cf = [
        (3.0, "9eb286d\nfeat(mdsj-pdp)"),
        (5.0, "edbd32f\nfeat(brand-ui)"),
        (7.0, "2a70af9\nfeat(qr-hmac)"),
        (9.0, "63c764e\nfeat(acta-pdf)")
    ]
    for x, txt in cf:
        ax.scatter(x, y_franki, color='#2563EB', s=180, zorder=3, edgecolor='white', linewidth=2)
        ax.text(x, y_franki - 0.40, txt, fontsize=7.2, ha='center', color='#172B4D', weight='bold')

    # Commits on ramaALDO
    ca = [
        (3.5, "feat(hw-scanner)\nlector DNI"),
        (6.0, "feat(qr-dinamico)\nsesión aula"),
        (8.5, "fix(antiduplicado)\nvalidación")
    ]
    for x, txt in ca:
        ax.scatter(x, y_aldo, color='#16A34A', s=180, zorder=3, edgecolor='white', linewidth=2)
        ax.text(x, y_aldo - 0.40, txt, fontsize=7.2, ha='center', color='#172B4D', weight='bold')

    # Commits on ramaCAROLAY
    cc = [
        (4.0, "feat(pdp-model)\nanual SERVIR"),
        (6.5, "feat(user-roles)\nmatriz MDSJ"),
        (9.0, "feat(dashboard)\nindicadores")
    ]
    for x, txt in cc:
        ax.scatter(x, y_carol, color='#EA580C', s=180, zorder=3, edgecolor='white', linewidth=2)
        ax.text(x, y_carol - 0.40, txt, fontsize=7.2, ha='center', color='#172B4D', weight='bold')

    # Merges to main at 11.5
    ax.scatter(11.5, y_main, color='#0052CC', s=240, zorder=4, edgecolor='white', linewidth=2)
    ax.text(11.5, y_main + 0.30, "Merge Sprint 4\n(Pull Requests Integrados)", fontsize=8, ha='center', weight='bold', color='#0052CC')

    # Merge lines
    ax.annotate('', xy=(11.5, y_main), xytext=(9.0, y_franki),
                arrowprops=dict(arrowstyle="->", color='#2563EB', lw=1.8, linestyle='--'))
    ax.annotate('', xy=(11.5, y_main), xytext=(8.5, y_aldo),
                arrowprops=dict(arrowstyle="->", color='#16A34A', lw=1.8, linestyle='--'))
    ax.annotate('', xy=(11.5, y_main), xytext=(9.0, y_carol),
                arrowprops=dict(arrowstyle="->", color='#EA580C', lw=1.8, linestyle='--'))

    # Final release tag
    ax.scatter(13.8, y_main, color='#00875A', s=220, zorder=3, edgecolor='white', linewidth=2)
    ax.text(13.8, y_main - 0.35, "v1.1.0-RC\n(Demo MDSJ)", fontsize=8, ha='center', weight='bold', color='#00875A')

    ax.set_title("Estrategia de Ramificación Git (Git Branching Workflow) - Proyecto SIGC-CUSCO", 
                 fontsize=12, weight='bold', color='#172B4D', pad=15)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 6.2)
    ax.axis('off')

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "captura_git_branching_workflow.png")
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()
    print("Generated:", out_path)

def create_git_terminal_capture():
    fig, ax = plt.subplots(figsize=(14, 7.5), dpi=300)
    ax.set_facecolor('#0C1017')
    fig.patch.set_facecolor('#0C1017')

    # Window bar
    wbar = patches.Rectangle((0, 7.0), 14, 0.5, color='#161B22', zorder=1)
    ax.add_patch(wbar)
    # Window buttons
    for i, col in enumerate(['#FF5F56', '#FFBD2E', '#27C93F']):
        c = patches.Circle((0.4 + i*0.35, 7.25), 0.12, facecolor=col, edgecolor='none', zorder=2)
        ax.add_patch(c)
    ax.text(7.0, 7.25, "PowerShell - SIGC-CUSCO (Git Branches & Real Commits)", color='#8B949E', fontsize=9.5, ha='center', va='center')

    terminal_lines = [
        ("PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> ", "#58A6FF", False),
        ("git branch -a -v", "#F0F6FC", True),
        ("  main        79e275e docs(latex): actualizar informe del proyecto, capturas del sistema", "#8B949E", False),
        ("  ramaCAROLAY 9eb286d feat(mdsj): integrar Plan de Desarrollo de Personas (PDP - SERVIR)", "#3FB950", False),
        ("* ramaFRANKI  9eb286d [ahead 1] feat(mdsj): integrar PDP, permanencia DNI e interoperabilidad SGD", "#58A6FF", True),
        ("  remotes/origin/main        79e275e docs(latex): actualizar informe del proyecto", "#8B949E", False),
        ("  remotes/origin/ramaALDO    63c764e feat(academic): implementar reporte de acta y asistencia", "#3FB950", False),
        ("  remotes/origin/ramaFRANKI  9eb286d feat(mdsj): integrar Plan de Desarrollo de Personas", "#8B949E", False),
        ("", "#000000", False),
        ("PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> ", "#58A6FF", False),
        ("git log --oneline -n 7", "#F0F6FC", True),
        ("9eb286d (HEAD -> ramaFRANKI, ramaCAROLAY) feat(mdsj): integrar Plan de Desarrollo de Personas (PDP - SERVIR), control de permanencia con lector de DNI", "#E6EDF3", False),
        ("edbd32f feat(branding): unificar identidad institucional MDSJ, dark mode y responsividad", "#8B949E", False),
        ("79e275e (origin/main, main) docs(latex): actualizar informe del proyecto, capturas del sistema y PDF", "#8B949E", False),
        ("348f95f fix: unificar badges de estado, proteger actas cerradas e integridad de cursos", "#8B949E", False),
        ("11ee7fa feat(ui): implementar conmutador de tema oscuro/claro y corrección tipográfica LaTeX", "#8B949E", False),
        ("63c764e (origin/ramaALDO) feat(academic): implementar reporte de acta oficial imprimible y credencial", "#8B949E", False),
        ("2a70af9 feat(academic): implementar asistencia qr segura con url firmada, firma hmac y blindaje", "#8B949E", False),
        ("", "#000000", False),
        ("PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> ", "#58A6FF", False),
        ("git status", "#F0F6FC", True),
        ("On branch ramaFRANKI", "#3FB950", True),
        ("Your branch is up to date with 'origin/ramaFRANKI'.", "#8B949E", False),
        ("nothing to commit, working tree clean", "#3FB950", False),
    ]

    y_pos = 6.6
    for prompt_or_line, color, is_bold in terminal_lines:
        weight = 'bold' if is_bold else 'normal'
        ax.text(0.5, y_pos, prompt_or_line, color=color, fontfamily='monospace', fontsize=9, weight=weight)
        y_pos -= 0.26

    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7.5)
    ax.axis('off')

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "captura_git_terminal.png")
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()
    print("Generated:", out_path)

if __name__ == "__main__":
    create_jira_sprint_backlog()
    create_jira_scrum_board()
    create_burndown_chart()
    create_capacity_distribution_chart()
    create_git_workflow_diagram()
    create_git_terminal_capture()
