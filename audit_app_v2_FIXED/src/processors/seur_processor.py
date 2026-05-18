"""
Procesador de auditoría SEUR
Lógica específica para SEUR según CODEX_SEUR_AUDITORIA_v1_0.md
"""

import pandas as pd
import numpy as np
from io import BytesIO
from pathlib import Path
import pdfplumber
from datetime import datetime
import sys
from pathlib import Path

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.logger import setup_logger
from config.app_config import APP_CONFIG

logger = setup_logger("SEUR_Processor")

class SEURProcessor:
    """Procesar auditoría SEUR"""
    
    def __init__(self, tariff_file=None, invoice_file=None, detail_file=None, 
                 expeditions_file=None, audit_month=None):
        """
        Inicializar procesador SEUR
        
        Args:
            tariff_file: Archivo de tarifas (PDF o XLSX)
            invoice_file: Factura PDF
            detail_file: Desglose factura (XLSX)
            expeditions_file: Expediciones (XLSX) - opcional
            audit_month: Mes de la auditoría
        """
        self.tariff_file = tariff_file
        self.invoice_file = invoice_file
        self.detail_file = detail_file
        self.expeditions_file = expeditions_file
        self.audit_month = audit_month
        
        self.tolerances = APP_CONFIG['tolerances']
        
        # DataFrames internos
        self.tariffs_df = None
        self.invoice_pdf_data = None
        self.detail_df = None
        self.expeditions_df = None
        self.result = None
    
    def process(self):
        """Ejecutar auditoría completa"""
        try:
            logger.info("Iniciando procesamiento SEUR...")
            
            # Paso 1: Leer desglose de factura (fuente principal de detalle)
            logger.info("Paso 1: Leyendo desglose de factura...")
            self.detail_df = self._read_invoice_detail()
            logger.info(f"Desglose cargado: {len(self.detail_df)} líneas")
            
            # Paso 2: Validar factura PDF
            logger.info("Paso 2: Validando factura PDF...")
            self.invoice_pdf_data = self._extract_invoice_pdf()
            self._validate_invoice_totals()
            
            # Paso 3: Leer tarifas
            logger.info("Paso 3: Leyendo tarifas contractuales...")
            self.tariffs_df = self._read_tariffs()
            logger.info(f"Tarifas cargadas: {len(self.tariffs_df)} líneas")
            
            # Paso 4: Leer expediciones (opcional)
            if self.expeditions_file:
                logger.info("Paso 4: Leyendo expediciones...")
                self.expeditions_df = self._read_expeditions()
                logger.info(f"Expediciones cargadas: {len(self.expeditions_df)}")
            
            # Paso 5: Normalizar datos
            logger.info("Paso 5: Normalizando datos...")
            self.detail_df = self._normalize_detail()
            
            # Paso 6: Calcular coste esperado
            logger.info("Paso 6: Calculando costes esperados...")
            self.detail_df = self._calculate_expected_costs()
            
            # Paso 7: Comparar y generar reportes
            logger.info("Paso 7: Comparando y generando reportes...")
            self.result = self._generate_audit_result()
            
            logger.info("✅ Auditoría completada exitosamente")
            return self.result
        
        except Exception as e:
            logger.error(f"❌ Error en procesamiento: {str(e)}", exc_info=True)
            raise
    
    def _read_invoice_detail(self):
        """Leer desglose de factura SEUR (XLSX)"""
        try:
            df = pd.read_excel(self.detail_file)
            
            # Validar columnas esperadas
            required_cols = [
                'Numero Expedicion', 'Servicio', 'Peso', 
                'Importe facturado (sin impuestos)', 'Claves Expedicion'
            ]
            
            missing = [col for col in required_cols if col not in df.columns]
            if missing:
                raise ValueError(f"Columnas faltantes: {missing}")
            
            return df
        
        except Exception as e:
            logger.error(f"Error leyendo desglose factura: {str(e)}")
            raise
    
    def _extract_invoice_pdf(self):
        """Extraer metadatos de factura PDF"""
        try:
            invoice_data = {
                'numero_factura': None,
                'fecha': None,
                'cliente': None,
                'nif_cliente': None,
                'base_imponible': None,
                'iva': None,
                'total_factura': None,
                'numero_expediciones': None
            }
            
            with pdfplumber.open(self.invoice_file) as pdf:
                # Extraer texto de primera página
                text = pdf.pages[0].extract_text()
                
                # Buscar patrones conocidos (ejemplo básico)
                if "GOLD DIVISION" in text:
                    invoice_data['cliente'] = "GOLD DIVISION, S.L."
                    invoice_data['nif_cliente'] = "B02997625"
                
                # Buscar número de factura
                if "Nº Factura:" in text:
                    parts = text.split("Nº Factura:")
                    if len(parts) > 1:
                        invoice_data['numero_factura'] = parts[1][:20].strip()
            
            return invoice_data
        
        except Exception as e:
            logger.warning(f"Error extrayendo PDF: {str(e)}")
            return {}
    
    def _validate_invoice_totals(self):
        """Validar que el desglose cuadra con la factura PDF"""
        try:
            total_detail = self.detail_df['Importe facturado (sin impuestos)'].sum()
            
            logger.info(f"Total desglose: €{total_detail:.2f}")
            if self.invoice_pdf_data.get('base_imponible'):
                total_pdf = self.invoice_pdf_data['base_imponible']
                logger.info(f"Total PDF: €{total_pdf:.2f}")
                
                if abs(total_detail - total_pdf) > 0.01:
                    logger.warning(f"⚠️ Descuadre: €{abs(total_detail - total_pdf):.2f}")
        
        except Exception as e:
            logger.warning(f"Error validando totales: {str(e)}")
    
    def _read_tariffs(self):
        """Leer tarifas contractuales SEUR"""
        try:
            # Las tarifas pueden ser PDF o XLSX
            if self.tariff_file.name.endswith('.xlsx'):
                return pd.read_excel(self.tariff_file)
            else:
                # Placeholder para tarifas PDF
                logger.warning("Lectura de tarifas PDF no implementada. Usando tarifas de ejemplo.")
                return self._create_sample_tariffs()
        
        except Exception as e:
            logger.error(f"Error leyendo tarifas: {str(e)}")
            raise
    
    def _create_sample_tariffs(self):
        """Crear tarifas de ejemplo para testing"""
        data = {
            'servicio': ['S-24', 'S-24', 'S-24', 'S-13', 'S-13'],
            'zona': ['Nacional', 'Nacional', 'Nacional', 'Nacional', 'Nacional'],
            'peso_desde_kg': [0, 1.0, 5.0, 0, 1.0],
            'peso_hasta_kg': [1.0, 5.0, 50.0, 1.0, 5.0],
            'tarifa_base_eur': [3.16, 5.36, 8.75, 4.42, 6.80],
            'tarifa_exceso_kg_eur': [0, 0, 1.50, 0, 0]
        }
        return pd.DataFrame(data)
    
    def _read_expeditions(self):
        """Leer expediciones (opcional)"""
        try:
            # Leer el archivo saltando filas de cabecera
            df = pd.read_excel(self.expeditions_file, skiprows=2)
            return df
        except Exception as e:
            logger.warning(f"Error leyendo expediciones: {str(e)}")
            return pd.DataFrame()
    
    def _normalize_detail(self):
        """Normalizar columnas del desglose"""
        df = self.detail_df.copy()
        
        # Mapear servicio
        service_map = {
            'S-24': 'S-24',
            'S-13': 'S-13',
            'S-12': 'S-12',
            'S-10': 'S-10'
        }
        
        df['servicio_normalizado'] = df['Servicio'].map(service_map)
        
        # Peso tarifable: máximo entre peso real y volumétrico
        df['peso_volumetrico_kg'] = df.get('Peso Volumetrico', 0)
        df['peso_tarifable_kg'] = df[['Peso', 'peso_volumetrico_kg']].max(axis=1)
        
        # Determinar tramo
        df['tramo_aplicado'] = df['peso_tarifable_kg'].apply(self._get_tramo)
        
        return df
    
    def _get_tramo(self, peso):
        """Determinar tramo de peso (aplica siempre superior)"""
        tramos = [0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 7.0, 10.0, 15.0, 20.0, 30.0]
        
        for tramo in tramos:
            if peso <= tramo:
                return tramo
        
        return None  # Peso supera máximo
    
    def _calculate_expected_costs(self):
        """Calcular coste esperado según tarifas"""
        df = self.detail_df.copy()
        
        results = []
        
        for idx, row in df.iterrows():
            servicio = row['servicio_normalizado']
            tramo = row['tramo_aplicado']
            peso_tarifable = row['peso_tarifable_kg']
            
            # Buscar tarifa
            tariff_row = self.tariffs_df[
                (self.tariffs_df['servicio'] == servicio) &
                (self.tariffs_df['peso_hasta_kg'] >= peso_tarifable) &
                (self.tariffs_df['peso_desde_kg'] < peso_tarifable)
            ]
            
            if len(tariff_row) > 0:
                tarifa_base = tariff_row.iloc[0]['tarifa_base_eur']
                expected_cost = tarifa_base
                estado = "OK"
            else:
                expected_cost = None
                estado = "TARIFA_NO_LOCALIZADA"
            
            results.append({
                'tarifa_esperada': expected_cost,
                'estado_calculo': estado
            })
        
        for key, val in results[0].items():
            df[key] = [r[key] for r in results]
        
        return df
    
    def _generate_audit_result(self):
        """Generar resultado final de auditoría"""
        
        # Calcular diferencias
        self.detail_df['importe_facturado'] = self.detail_df['Importe facturado (sin impuestos)']
        self.detail_df['diferencia_eur'] = (
            self.detail_df['importe_facturado'] - self.detail_df['tarifa_esperada']
        ).round(2)
        
        self.detail_df['diferencia_pct'] = (
            (self.detail_df['diferencia_eur'] / self.detail_df['tarifa_esperada'] * 100)
            .round(2)
        ).fillna(0)
        
        # Clasificar estado
        self.detail_df['estado'] = self.detail_df.apply(self._classify_state, axis=1)
        
        # Resumen
        summary = {
            'total_invoiced': self.detail_df['importe_facturado'].sum(),
            'total_expected': self.detail_df['tarifa_esperada'].sum(),
            'total_difference_eur': (
                self.detail_df['importe_facturado'].sum() - 
                self.detail_df['tarifa_esperada'].sum()
            ),
            'expeditions_count': len(self.detail_df),
            'lines_ok': len(self.detail_df[self.detail_df['estado'] == 'OK']),
            'lines_diff': len(self.detail_df[self.detail_df['estado'] != 'OK'])
        }
        summary['total_difference_pct'] = (
            summary['total_difference_eur'] / summary['total_expected'] * 100
            if summary['total_expected'] > 0 else 0
        )
        
        # Diferencias
        differences = self.detail_df[self.detail_df['estado'] != 'OK'].copy()
        differences['diferencia_abs'] = differences['diferencia_eur'].abs()
        
        return {
            'summary': summary,
            'summary_detail': pd.DataFrame([
                {'Concepto': 'Total Facturado', 'Importe': f"€{summary['total_invoiced']:.2f}"},
                {'Concepto': 'Total Esperado', 'Importe': f"€{summary['total_expected']:.2f}"},
                {'Concepto': 'Diferencia €', 'Importe': f"€{summary['total_difference_eur']:.2f}"},
                {'Concepto': 'Diferencia %', 'Importe': f"{summary['total_difference_pct']:.2f}%"},
            ]),
            'detail_lines': self.detail_df[[
                'Numero Expedicion', 'Servicio', 'Peso', 
                'importe_facturado', 'tarifa_esperada', 'diferencia_eur', 
                'diferencia_pct', 'estado'
            ]],
            'differences': differences[[
                'Numero Expedicion', 'Servicio', 'Peso',
                'importe_facturado', 'tarifa_esperada', 'diferencia_eur',
                'diferencia_pct', 'estado'
            ]],
            'errors': self.detail_df[self.detail_df['estado'] == 'TARIFA_NO_LOCALIZADA'][[
                'Numero Expedicion', 'Servicio', 'Peso', 'estado_calculo'
            ]] if len(self.detail_df[self.detail_df['estado'] == 'TARIFA_NO_LOCALIZADA']) > 0 else pd.DataFrame()
        }
    
    def _classify_state(self, row):
        """Clasificar el estado de una línea"""
        if row['estado_calculo'] == 'TARIFA_NO_LOCALIZADA':
            return 'TARIFA_NO_LOCALIZADA'
        
        diff_eur = row['diferencia_eur']
        diff_pct = abs(row['diferencia_pct'])
        
        if abs(diff_eur) <= self.tolerances['redondeo']:
            return 'OK_REDONDEO'
        elif diff_pct <= self.tolerances['revisar']:
            return 'OK' if abs(diff_eur) < 0.01 else 'REVISAR'
        elif abs(diff_eur) > 5:
            return 'ERROR_CRITICO'
        else:
            return 'ERROR_TARIFA'
