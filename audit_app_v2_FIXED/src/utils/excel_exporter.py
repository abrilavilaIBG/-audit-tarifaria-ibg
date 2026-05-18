"""
Generador de reportes en Excel
"""

import pandas as pd
from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

class AuditExporter:
    """Exportador de auditoría a Excel"""
    
    def __init__(self):
        self.header_fill = PatternFill(start_color="1f77b4", end_color="1f77b4", fill_type="solid")
        self.header_font = Font(bold=True, color="FFFFFF")
        self.error_fill = PatternFill(start_color="ffcccc", end_color="ffcccc", fill_type="solid")
        self.warning_fill = PatternFill(start_color="ffffcc", end_color="ffffcc", fill_type="solid")
        self.success_fill = PatternFill(start_color="ccffcc", end_color="ccffcc", fill_type="solid")
        self.border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
    
    def generate_excel(self, result, carrier):
        """Generar Excel con todos los resultados"""
        
        # Crear workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "Resumen"
        
        # Hoja 1: Resumen Ejecutivo
        self._create_summary_sheet(wb, result, carrier)
        
        # Hoja 2: Detalle
        self._create_detail_sheet(wb, result)
        
        # Hoja 3: Diferencias
        self._create_differences_sheet(wb, result)
        
        # Hoja 4: Errores
        if 'errors' in result and len(result['errors']) > 0:
            self._create_errors_sheet(wb, result)
        
        # Hoja 5: Control
        self._create_control_sheet(wb, result)
        
        # Guardar en BytesIO
        output = BytesIO()
        wb.save(output)
        output.seek(0)
        
        return output.getvalue()
    
    def _create_summary_sheet(self, wb, result, carrier):
        """Crear hoja de resumen"""
        ws = wb.active
        
        # Título
        ws.merge_cells('A1:E1')
        title_cell = ws['A1']
        title_cell.value = f"AUDITORÍA TARIFARIA - {carrier}"
        title_cell.font = Font(bold=True, size=14, color="FFFFFF")
        title_cell.fill = self.header_fill
        title_cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[1].height = 25
        
        # Métricas principales
        row = 3
        summary = result['summary']
        
        metrics = [
            ("Total Facturado (€)", f"{summary['total_invoiced']:.2f}"),
            ("Total Esperado (€)", f"{summary['total_expected']:.2f}"),
            ("Diferencia (€)", f"{summary['total_difference_eur']:.2f}"),
            ("Diferencia (%)", f"{summary['total_difference_pct']:.2f}%"),
            ("Expediciones Auditadas", f"{summary['expeditions_count']}"),
            ("Líneas OK", f"{summary.get('lines_ok', 0)}"),
            ("Líneas con Diferencia", f"{summary.get('lines_diff', 0)}"),
        ]
        
        for label, value in metrics:
            ws[f'A{row}'] = label
            ws[f'A{row}'].font = Font(bold=True)
            ws[f'B{row}'] = value
            ws[f'B{row}'].alignment = Alignment(horizontal="right")
            row += 1
        
        # Ajustar ancho de columnas
        ws.column_dimensions['A'].width = 30
        ws.column_dimensions['B'].width = 20
    
    def _create_detail_sheet(self, wb, result):
        """Crear hoja de detalle línea a línea"""
        detail_df = result['detail_lines']
        
        ws = wb.create_sheet("Detalle")
        
        # Escribir headers
        for col_num, header in enumerate(detail_df.columns, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.font = self.header_font
            cell.fill = self.header_fill
            cell.border = self.border
        
        # Escribir datos
        for r_idx, row in enumerate(detail_df.values, 2):
            for c_idx, value in enumerate(row, 1):
                cell = ws.cell(row=r_idx, column=c_idx)
                cell.value = value
                cell.border = self.border
                
                # Colorear según estado
                if c_idx == detail_df.columns.get_loc('estado') + 1 if 'estado' in detail_df.columns else False:
                    if 'ERROR' in str(value):
                        cell.fill = self.error_fill
                    elif 'REVISAR' in str(value):
                        cell.fill = self.warning_fill
                    elif 'OK' in str(value):
                        cell.fill = self.success_fill
        
        # Ajustar columnas
        for col in ws.columns:
            max_length = 0
            column = get_column_letter(col[0].column)
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column].width = adjusted_width
    
    def _create_differences_sheet(self, wb, result):
        """Crear hoja con las diferencias"""
        differences_df = result['differences']
        
        if len(differences_df) == 0:
            return
        
        ws = wb.create_sheet("Diferencias")
        
        # Ordenar por diferencia absoluta descendente
        differences_df = differences_df.sort_values('diferencia_abs', ascending=False)
        
        # Escribir headers
        for col_num, header in enumerate(differences_df.columns, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.font = self.header_font
            cell.fill = self.header_fill
            cell.border = self.border
        
        # Escribir datos
        for r_idx, row in enumerate(differences_df.values, 2):
            for c_idx, value in enumerate(row, 1):
                cell = ws.cell(row=r_idx, column=c_idx)
                cell.value = value
                cell.border = self.border
                
                # Resaltar diferencias grandes
                if isinstance(value, (int, float)) and value > 5:
                    cell.fill = self.error_fill
        
        # Ajustar columnas
        for col in ws.columns:
            max_length = 0
            column = get_column_letter(col[0].column)
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column].width = adjusted_width
    
    def _create_errors_sheet(self, wb, result):
        """Crear hoja con errores"""
        errors_df = result.get('errors', pd.DataFrame())
        
        if len(errors_df) == 0:
            return
        
        ws = wb.create_sheet("Errores")
        
        # Escribir headers
        for col_num, header in enumerate(errors_df.columns, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.font = self.header_font
            cell.fill = self.error_fill
            cell.border = self.border
        
        # Escribir datos
        for r_idx, row in enumerate(errors_df.values, 2):
            for c_idx, value in enumerate(row, 1):
                cell = ws.cell(row=r_idx, column=c_idx)
                cell.value = value
                cell.border = self.border
                cell.fill = self.error_fill
        
        # Ajustar columnas
        for col in ws.columns:
            max_length = 0
            column = get_column_letter(col[0].column)
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column].width = adjusted_width
    
    def _create_control_sheet(self, wb, result):
        """Crear hoja de control"""
        ws = wb.create_sheet("Control")
        
        summary = result['summary']
        
        # Validaciones
        ws['A1'] = "CONTROL DE FACTURA"
        ws['A1'].font = Font(bold=True, size=12)
        
        controls = [
            ("Total Facturado", summary['total_invoiced']),
            ("Total Esperado", summary['total_expected']),
            ("Diferencia Absoluta", summary['total_difference_eur']),
            ("Diferencia Porcentaje", f"{summary['total_difference_pct']}%"),
            ("", ""),
            ("TOLERANCIAS", ""),
            ("Redondeo (≤0.02€)", "0.02"),
            ("Revisar (≤1%)", "1%"),
            ("Crítico (>5€)", "5"),
        ]
        
        row = 2
        for label, value in controls:
            ws[f'A{row}'] = label
            ws[f'A{row}'].font = Font(bold=True if label else False)
            ws[f'B{row}'] = value
            row += 1
        
        ws.column_dimensions['A'].width = 30
        ws.column_dimensions['B'].width = 20
