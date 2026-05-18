"""
Gestor de archivos y almacenamiento temporal
"""

import os
from pathlib import Path
from datetime import datetime
import tempfile
import shutil

class FileManager:
    """Gestor de archivos de entrada y salida"""
    
    def __init__(self, base_dir=None):
        if base_dir is None:
            self.base_dir = Path(tempfile.gettempdir()) / "audit_app"
        else:
            self.base_dir = Path(base_dir)
        
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.uploads_dir = self.base_dir / "uploads"
        self.outputs_dir = self.base_dir / "outputs"
        self.temp_dir = self.base_dir / "temp"
        
        self.uploads_dir.mkdir(parents=True, exist_ok=True)
        self.outputs_dir.mkdir(parents=True, exist_ok=True)
        self.temp_dir.mkdir(parents=True, exist_ok=True)
    
    def save_uploaded_file(self, uploaded_file, carrier=None, file_type=None):
        """Guardar archivo cargado"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if carrier:
            save_dir = self.uploads_dir / carrier
            save_dir.mkdir(parents=True, exist_ok=True)
        else:
            save_dir = self.uploads_dir
        
        filename = f"{timestamp}_{uploaded_file.name}"
        file_path = save_dir / filename
        
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getvalue())
        
        return file_path
    
    def get_output_path(self, carrier, file_extension="xlsx"):
        """Obtener ruta para archivo de salida"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"AUDITORIA_{carrier}_{timestamp}.{file_extension}"
        
        output_path = self.outputs_dir / carrier
        output_path.mkdir(parents=True, exist_ok=True)
        
        return output_path / output_file
    
    def cleanup_old_files(self, days=7):
        """Limpiar archivos temporales antiguos"""
        import time
        current_time = time.time()
        seconds = days * 24 * 60 * 60
        
        for file in self.temp_dir.glob("*"):
            if os.path.isfile(file):
                if os.stat(file).st_mtime < current_time - seconds:
                    os.remove(file)
