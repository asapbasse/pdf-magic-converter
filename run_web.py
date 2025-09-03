#!/usr/bin/env python3
"""
PDF Converter Pro - Interface Web
Point d'entrée pour l'application Flask avec interface HTML/CSS/Tailwind
"""

import sys
import os
import webbrowser
import threading
import time
from pathlib import Path

def check_dependencies():
    """Vérifier les dépendances"""
    missing = []
    
    try:
        import flask
        print("✅ Flask disponible")
    except ImportError:
        missing.append("flask")
    
    try:
        import pdf2image
        print("✅ pdf2image disponible")
    except ImportError:
        missing.append("pdf2image")
    
    try:
        from PIL import Image
        print("✅ Pillow disponible")
    except ImportError:
        missing.append("pillow")
    
    if missing:
        print(f"\n❌ Modules manquants: {', '.join(missing)}")
        print("\nInstallation:")
        print("pip install " + " ".join(missing))
        print("brew install poppler  # macOS")
        return False
    
    return True

def check_structure():
    """Vérifier la structure du projet"""
    current_dir = Path.cwd()
    
    # Vérifier les fichiers essentiels
    app_file = current_dir / "app.py"
    templates_dir = current_dir / "templates"
    index_file = templates_dir / "index.html"
    
    print("🔍 Vérification de la structure du projet:")
    
    if not app_file.exists():
        print("❌ app.py non trouvé à la racine")
        print("   Déplacez src/app.py vers la racine du projet")
        return False
    else:
        print("✅ app.py trouvé")
    
    if not templates_dir.exists():
        print("❌ Dossier templates/ non trouvé")
        print("   Créez le dossier: mkdir templates")
        return False
    else:
        print("✅ Dossier templates/ trouvé")
    
    if not index_file.exists():
        print("❌ templates/index.html non trouvé")
        print("   Copiez le fichier HTML dans templates/index.html")
        return False
    else:
        print("✅ templates/index.html trouvé")
    
    # Créer les dossiers nécessaires
    for folder in ["uploads", "outputs", "static"]:
        folder_path = current_dir / folder
        if not folder_path.exists():
            folder_path.mkdir()
            print(f"📁 Dossier {folder}/ créé")
        else:
            print(f"✅ Dossier {folder}/ trouvé")
    
    return True

def open_browser_delayed(url, delay=2):
    """Ouvre le navigateur après un délai"""
    def open_browser():
        time.sleep(delay)
        print(f"🌐 Ouverture de {url}")
        webbrowser.open(url)
    
    thread = threading.Thread(target=open_browser)
    thread.daemon = True
    thread.start()

def main():
    """Fonction principale"""
    print("🚀 PDF Converter Pro - Interface Web")
    print("====================================")
    
    # Vérifier la structure
    if not check_structure():
        print("\n💡 Instructions de correction:")
        print("1. mv src/app.py . (déplacer app.py à la racine)")
        print("2. mkdir -p templates")
        print("3. Copier le fichier HTML dans templates/index.html")
        sys.exit(1)
    
    # Vérifier les dépendances
    if not check_dependencies():
        sys.exit(1)
    
    # Importer l'application Flask
    try:
        from app import app
        
        print("✅ Application Flask prête")
        print("🌐 Interface web disponible sur: http://localhost:5792")
        print("🎨 Interface moderne avec HTML, CSS, Tailwind et JavaScript")
        print("\n💡 L'application va s'ouvrir automatiquement dans votre navigateur...")
        print("   Appuyez sur Ctrl+C pour arrêter le serveur")
        
        # Ouvrir le navigateur automatiquement
        open_browser_delayed("http://localhost:5792")
        
        # Lancer le serveur Flask
        app.run(
            debug=False,
            host='127.0.0.1',  # Localhost seulement pour plus de sécurité
            port=5792,
            use_reloader=False
        )
        
    except KeyboardInterrupt:
        print("\n👋 Serveur arrêté par l'utilisateur")
        sys.exit(0)
    except ImportError as e:
        print(f"💥 Erreur d'import: {e}")
        print("\nVérifiez que app.py est à la racine du projet")
        sys.exit(1)
    except Exception as e:
        print(f"💥 Erreur lors du démarrage: {e}")
        print("\nVérifications:")
        print("1. app.py est-il à la racine?")
        print("2. templates/index.html existe-t-il?")
        print("3. Toutes les dépendances sont-elles installées?")
        sys.exit(1)

if __name__ == "__main__":
    main()