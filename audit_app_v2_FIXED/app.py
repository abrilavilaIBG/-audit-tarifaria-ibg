"""
AUDITORÍA TARIFARIA DE TRANSPORTISTAS - APLICACIÓN PRINCIPAL
Autor: IBG | Versión: 1.0
Descripción: Sistema modular para auditar facturas de transportistas contra tarifas contractuales
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import sys
from pathlib import Path

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from config.app_config import APP_CONFIG, TRANSPORTISTAS_CONFIG
from utils.file_manager import FileManager
from utils.logger import setup_logger
from processors.seur_processor import SEURProcessor
from utils.excel_exporter import AuditExporter

# Configurar página de Streamlit
st.set_page_config(
    page_title="Auditoría Tarifaria IBG",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Setup logging
logger = setup_logger("audit_app")

# CSS personalizado
st.markdown("""
<style>
    :root {
        --primary-color: #1f77b4;
        --danger-color: #d62728;
        --success-color: #2ca02c;
        --warning-color: #ff7f0e;
    }
    
    .header-style {
        color: #1f77b4;
        font-weight: 700;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .subheader-style {
        color: #555;
        font-size: 1.1rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .error-box {
        background-color: #ffebee;
        border-left: 4px solid #d62728;
        padding: 12px;
        border-radius: 4px;
        color: #c62828;
    }
    
    .success-box {
        background-color: #e8f5e9;
        border-left: 4px solid #2ca02c;
        padding: 12px;
        border-radius: 4px;
        color: #2e7d32;
    }
    
    .warning-box {
        background-color: #fff3e0;
        border-left: 4px solid #ff7f0e;
        padding: 12px;
        border-radius: 4px;
        color: #e65100;
    }
</style>
""", unsafe_allow_html=True)

def render_header():
    """Renderizar cabecera de la aplicación"""
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown('<div class="header-style">📊 Auditoría Tarifaria IBG</div>', 
                   unsafe_allow_html=True)
        st.markdown('<div class="subheader-style">Análisis de facturas vs tarifas contractuales</div>', 
                   unsafe_allow_html=True)
    with col2:
        st.markdown(f"<small>v{APP_CONFIG['version']} | {datetime.now().strftime('%d/%m/%Y')}</small>", 
                   unsafe_allow_html=True)

def render_sidebar():
    """Renderizar barra lateral de navegación"""
    with st.sidebar:
        st.title("⚙️ Configuración")
        
        selected_carrier = st.selectbox(
            "Seleccionar Transportista",
            options=list(TRANSPORTISTAS_CONFIG.keys()),
            help="Elige el transportista a auditar"
        )
        
        audit_month = st.date_input(
            "Mes de Auditoría",
            value=datetime.now(),
            help="Selecciona el mes de la factura"
        )
        
        st.divider()
        
        st.markdown("### 📁 Carga de archivos")
        st.markdown("""
        Carga estos archivos en orden:
        1. **Tarifas** (PDF o XLSX)
        2. **Factura** (PDF)
        3. **Desglose** (XLSX)
        4. **Expediciones** (XLSX)
        """)
        
        return selected_carrier, audit_month

def render_file_upload():
    """Renderizar panel de carga de archivos"""
    st.markdown("## 📤 Carga de Archivos")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        tariff_file = st.file_uploader(
            "Tarifas contractuales",
            type=["pdf", "xlsx", "csv"],
            key="tariff_upload",
            help="Archivo de tarifas PDF o XLSX"
        )
    
    with col2:
        invoice_file = st.file_uploader(
            "Factura PDF",
            type=["pdf"],
            key="invoice_upload",
            help="Factura en formato PDF"
        )
    
    with col3:
        detail_file = st.file_uploader(
            "Desglose factura",
            type=["xlsx", "csv"],
            key="detail_upload",
            help="Detalle de factura en Excel"
        )
    
    with col4:
        expeditions_file = st.file_uploader(
            "Expediciones",
            type=["xlsx", "csv"],
            key="expeditions_upload",
            help="Archivo de expediciones del mes"
        )
    
    return {
        "tariff": tariff_file,
        "invoice": invoice_file,
        "detail": detail_file,
        "expeditions": expeditions_file
    }

def validate_files(files_dict, carrier):
    """Validar que se han cargado los archivos necesarios"""
    required_files = TRANSPORTISTAS_CONFIG[carrier].get("required_files", [])
    
    errors = []
    for file_type in required_files:
        if not files_dict.get(file_type):
            errors.append(f"❌ Falta: {file_type.upper()}")
    
    return errors

def process_audit(carrier, files_dict, audit_month):
    """Procesar auditoría según el transportista seleccionado"""
    
    try:
        # Por ahora solo implementado SEUR
        if carrier == "SEUR":
            processor = SEURProcessor(
                tariff_file=files_dict["tariff"],
                invoice_file=files_dict["invoice"],
                detail_file=files_dict["detail"],
                expeditions_file=files_dict["expeditions"],
                audit_month=audit_month
            )
            
            result = processor.process()
            return result
        else:
            st.error(f"Procesador para {carrier} aún no implementado")
            return None
    
    except Exception as e:
        logger.error(f"Error al procesar auditoría: {str(e)}")
        st.error(f"Error: {str(e)}")
        return None

def render_results(result):
    """Renderizar resultados de la auditoría"""
    if not result:
        return
    
    st.markdown("## 📋 Resultados de Auditoría")
    
    # Métricas principales
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Facturado",
            f"€ {result['summary']['total_invoiced']:.2f}",
            help="Importe total facturado (sin IVA)"
        )
    
    with col2:
        st.metric(
            "Total Esperado",
            f"€ {result['summary']['total_expected']:.2f}",
            help="Importe total esperado según tarifas"
        )
    
    with col3:
        diff_eur = result['summary']['total_difference_eur']
        st.metric(
            "Diferencia €",
            f"€ {diff_eur:.2f}",
            delta=f"{result['summary']['total_difference_pct']:.2f}%",
            delta_color="inverse" if diff_eur > 0 else "off"
        )
    
    with col4:
        st.metric(
            "Expediciones auditadas",
            result['summary']['expeditions_count']
        )
    
    st.divider()
    
    # Tabs para diferentes vistas
    tab1, tab2, tab3, tab4 = st.tabs(
        ["📊 Resumen", "🔍 Detalle", "❌ Diferencias", "⚠️ Errores"]
    )
    
    with tab1:
        st.subheader("Resumen por Concepto")
        summary_df = result['summary_detail']
        st.dataframe(summary_df, use_container_width=True)
    
    with tab2:
        st.subheader("Detalle Línea a Línea")
        detail_df = result['detail_lines']
        
        # Filtro de estado
        status_filter = st.multiselect(
            "Filtrar por estado",
            options=detail_df['estado'].unique(),
            default=detail_df['estado'].unique()
        )
        
        filtered_df = detail_df[detail_df['estado'].isin(status_filter)]
        st.dataframe(filtered_df, use_container_width=True, height=400)
    
    with tab3:
        st.subheader("Líneas con Diferencias")
        differences_df = result['differences'].copy() if isinstance(result['differences'], pd.DataFrame) else pd.DataFrame()
        
        if len(differences_df) > 0:
            # Crear columna de diferencia absoluta si no existe
            if 'diferencia_abs' not in differences_df.columns and 'diferencia_eur' in differences_df.columns:
                differences_df['diferencia_abs'] = differences_df['diferencia_eur'].abs()
            
            # Ordenar por diferencia absoluta
            if 'diferencia_abs' in differences_df.columns:
                differences_df = differences_df.sort_values(
                    'diferencia_abs', 
                    ascending=False
                )
            
            st.dataframe(differences_df, use_container_width=True)
        else:
            st.success("✅ No hay diferencias detectadas")
    
    with tab4:
        st.subheader("Errores y Avisos")
        errors_df = result.get('errors', pd.DataFrame())
        
        if len(errors_df) > 0:
            st.dataframe(errors_df, use_container_width=True)
        else:
            st.success("✅ No se detectaron errores")
    
    st.divider()
    
    # Botón de descarga
    st.markdown("### 📥 Descarga de Resultados")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Generar Excel
        exporter = AuditExporter()
        excel_bytes = exporter.generate_excel(result, "SEUR")
        
        st.download_button(
            label="📊 Descargar Excel",
            data=excel_bytes,
            file_name=f"AUDITORIA_SEUR_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
    
    with col2:
        st.info("💾 El Excel contiene: Resumen | Detalle | Diferencias | Errores | Control")

def main():
    """Función principal de la aplicación"""
    render_header()
    
    carrier, audit_month = render_sidebar()
    
    st.markdown("---")
    
    files = render_file_upload()
    
    # Validar archivos
    validation_errors = validate_files(files, carrier)
    
    if validation_errors:
        for error in validation_errors:
            st.warning(error)
    else:
        st.success("✅ Todos los archivos requeridos cargados")
        
        if st.button("🚀 Procesar Auditoría", use_container_width=True, type="primary"):
            with st.spinner("⏳ Procesando auditoría..."):
                result = process_audit(carrier, files, audit_month)
                
                if result:
                    st.session_state.audit_result = result
                    st.success("✅ Auditoría completada")
    
    # Mostrar resultados si existen
    if "audit_result" in st.session_state:
        render_results(st.session_state.audit_result)

if __name__ == "__main__":
    main()
