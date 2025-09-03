#!/usr/bin/env python3
"""
PDF Converter Pro - Backend Flask
Interface web moderne avec HTML/CSS/Tailwind
"""

import os
import uuid
import shutil
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import zipfile
from datetime import datetime

# Suppression de l'avertissement Tk
os.environ['TK_SILENCE_DEPRECATION'] = '1'

# Import conditionnel de pdf2image
try:
    from pdf2image import convert_from_path
    PDF2IMAGE_AVAILABLE = True
except ImportError:
    PDF2IMAGE_AVAILABLE = False

# Initialisation Flask avec chemins absolus
app = Flask(__name__)
app.config['SECRET_KEY'] = 'pdf-converter-secret-key-2025'
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max

# Configuration des dossiers (chemins absolus)
BASE_DIR = Path(__file__).parent
UPLOAD_FOLDER = BASE_DIR / 'uploads'
OUTPUT_FOLDER = BASE_DIR / 'outputs'
TEMPLATES_FOLDER = BASE_DIR / 'templates'

# Créer les dossiers s'ils n'existent pas
UPLOAD_FOLDER.mkdir(exist_ok=True)
OUTPUT_FOLDER.mkdir(exist_ok=True)
TEMPLATES_FOLDER.mkdir(exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['OUTPUT_FOLDER'] = OUTPUT_FOLDER

# Extensions autorisées
ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    """Vérifie si le fichier est autorisé"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Page principale"""
    try:
        return render_template('index.html')
    except Exception as e:
        return f"""
        <h1>Erreur de configuration</h1>
        <p>Le template index.html n'a pas été trouvé.</p>
        <p>Erreur: {str(e)}</p>
        <p>Vérifiez que le fichier templates/index.html existe.</p>
        <hr>
        <p>Structure attendue:</p>
        <pre>
        pdf-converter-pro/
        ├── app.py
        ├── templates/
        │   └── index.html
        ├── uploads/
        └── outputs/
        </pre>
        """, 500

@app.route('/api/check-dependencies')
def check_dependencies():
    """API pour vérifier les dépendances"""
    return jsonify({
        'pdf2image_available': PDF2IMAGE_AVAILABLE,
        'status': 'ok' if PDF2IMAGE_AVAILABLE else 'missing_dependencies',
        'message': 'pdf2image disponible' if PDF2IMAGE_AVAILABLE else 'Installez: pip install pdf2image && brew install poppler'
    })

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """API pour uploader un fichier PDF"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'Aucun fichier dans la requête'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'Nom de fichier vide'}), 400
        
        if not file or not allowed_file(file.filename):
            return jsonify({'error': 'Type de fichier non autorisé. Seuls les PDF sont acceptés.'}), 400
        
        # Générer un ID unique pour cette conversion
        conversion_id = str(uuid.uuid4())
        filename = secure_filename(file.filename)
        
        # Créer un dossier spécifique pour cette conversion
        conversion_folder = UPLOAD_FOLDER / conversion_id
        conversion_folder.mkdir(exist_ok=True)
        
        # Sauvegarder le fichier
        file_path = conversion_folder / filename
        file.save(file_path)
        
        return jsonify({
            'success': True,
            'conversion_id': conversion_id,
            'filename': filename,
            'file_size': file_path.stat().st_size
        })
        
    except Exception as e:
        return jsonify({'error': f'Erreur lors de l\'upload: {str(e)}'}), 500

@app.route('/api/convert', methods=['POST'])
def convert_pdf():
    """API pour convertir le PDF"""
    if not PDF2IMAGE_AVAILABLE:
        return jsonify({
            'error': 'pdf2image non disponible. Installez: pip install pdf2image && brew install poppler'
        }), 500
    
    try:
        data = request.json
        conversion_id = data.get('conversion_id')
        output_format = data.get('format', 'PNG').upper()
        dpi = int(data.get('dpi', 300))
        
        if not conversion_id:
            return jsonify({'error': 'ID de conversion manquant'}), 400
        
        # Chemins
        conversion_folder = UPLOAD_FOLDER / conversion_id
        output_folder = OUTPUT_FOLDER / conversion_id
        output_folder.mkdir(exist_ok=True)
        
        # Trouver le fichier PDF
        pdf_files = list(conversion_folder.glob('*.pdf'))
        if not pdf_files:
            return jsonify({'error': 'Fichier PDF non trouvé'}), 404
        
        pdf_path = pdf_files[0]
        
        # Conversion
        print(f"Conversion de {pdf_path} en {output_format} à {dpi} DPI")
        images = convert_from_path(str(pdf_path), dpi=dpi, fmt=output_format.lower())
        
        converted_files = []
        pdf_name = pdf_path.stem
        
        for i, image in enumerate(images):
            page_num = i + 1
            ext = output_format.lower()
            filename = f"{pdf_name}_page_{page_num:03d}.{ext}"
            output_path = output_folder / filename
            
            # Sauvegarder selon le format
            if ext == "jpeg":
                image.save(output_path, "JPEG", quality=95, optimize=True)
            else:
                image.save(output_path, output_format)
            
            converted_files.append({
                'filename': filename,
                'page': page_num,
                'size': output_path.stat().st_size
            })
            
            print(f"Page {page_num}/{len(images)} convertie: {filename}")
        
        return jsonify({
            'success': True,
            'total_pages': len(images),
            'files': converted_files,
            'conversion_id': conversion_id
        })
        
    except Exception as e:
        print(f"Erreur de conversion: {str(e)}")
        return jsonify({'error': f'Erreur de conversion: {str(e)}'}), 500

@app.route('/api/download/<conversion_id>')
def download_files(conversion_id):
    """API pour télécharger les fichiers convertis"""
    try:
        output_folder = OUTPUT_FOLDER / conversion_id
        
        if not output_folder.exists():
            return jsonify({'error': 'Conversion non trouvée'}), 404
        
        # Créer un zip avec tous les fichiers
        zip_path = OUTPUT_FOLDER / f"{conversion_id}.zip"
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for file_path in output_folder.iterdir():
                if file_path.is_file():
                    zip_file.write(file_path, file_path.name)
        
        return send_file(
            zip_path, 
            as_attachment=True, 
            download_name=f"images_converties_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"
        )
        
    except Exception as e:
        return jsonify({'error': f'Erreur téléchargement: {str(e)}'}), 500

@app.route('/api/cleanup/<conversion_id>', methods=['DELETE'])
def cleanup_files(conversion_id):
    """API pour nettoyer les fichiers temporaires"""
    try:
        # Supprimer les dossiers de upload et output
        upload_folder = UPLOAD_FOLDER / conversion_id
        output_folder = OUTPUT_FOLDER / conversion_id
        zip_file = OUTPUT_FOLDER / f"{conversion_id}.zip"
        
        if upload_folder.exists():
            shutil.rmtree(upload_folder)
        if output_folder.exists():
            shutil.rmtree(output_folder)
        if zip_file.exists():
            zip_file.unlink()
            
        return jsonify({'success': True, 'message': 'Fichiers nettoyés'})
        
    except Exception as e:
        return jsonify({'error': f'Erreur nettoyage: {str(e)}'}), 500

@app.errorhandler(413)
def too_large(e):
    """Gestion des fichiers trop volumineux"""
    return jsonify({'error': 'Fichier trop volumineux (max 100MB)'}), 413

@app.errorhandler(404)
def not_found(e):
    """Gestion des pages non trouvées"""
    return jsonify({'error': 'Page non trouvée'}), 404

@app.errorhandler(500)
def internal_error(e):
    """Gestion des erreurs serveur"""
    return jsonify({'error': 'Erreur interne du serveur'}), 500

# Mode développement uniquement
if __name__ == '__main__':
    print("🚀 PDF Converter Pro - Mode Développement")
    print("=========================================")
    
   
    
    app.run(debug=True, host='127.0.0.1', port=5792)