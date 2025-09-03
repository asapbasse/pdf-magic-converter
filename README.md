# 🪄 PDF Magic Converter

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)](https://flask.palletsprojects.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-CSS-38B2AC.svg)](https://tailwindcss.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> Une application web moderne et élégante pour convertir vos documents PDF en images haute qualité avec une interface utilisateur exceptionnelle.



## ✨ Fonctionnalités

🎨 **Interface Ultra-Moderne**
- Design responsive avec **Tailwind CSS**
- **Drag & Drop** intuitif pour les fichiers
- **Animations fluides** et micro-interactions
- **Thème moderne** compatible tous appareils

⚡ **Performance & Qualité**
- Conversion **haute résolution** (72-600 DPI)
- Support **PNG, JPEG, TIFF**
- **Traitement batch** pour PDFs multi-pages
- **Compression optimisée** des images

🛠️ **Stack Technologique**
- **Backend** : Python + Flask
- **Frontend** : HTML5 + CSS3 + Tailwind CSS + JavaScript
- **Conversion** : pdf2image + Pillow
- **UI/UX** : Design system moderne avec animations

🔧 **Developer Experience**
- **API REST** complète
- **Structure modulaire** et maintenable
- **Documentation complète**
- **Scripts d'installation automatique**



## 🚀 Installation Rapide

### Prérequis
- Python 3.9+
- macOS, Windows ou Linux

### Installation automatique (Recommandée)

```bash
# Clonez le repository
git clone https://github.com/votre-username/pdf-magic-converter.git
cd pdf-magic-converter

# Installation automatique
./setup.sh  # macOS/Linux
# ou
setup.bat   # Windows

# Lancez l'application
python run_web.py
```

### Installation manuelle

<details>
<summary>Cliquez pour voir les détails</summary>

```bash
# 1. Clonez et naviguez
git clone https://github.com/asapbasse/pdf-magic-converter.git
cd pdf-magic-converter

# 2. Créez un environnement virtuel
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# 3. Installez les dépendances Python
pip install -r requirements.txt

# 4. Installez poppler (requis pour pdf2image)
# macOS
brew install poppler

# Ubuntu/Debian
sudo apt-get install poppler-utils

# Windows : Téléchargez depuis
# https://github.com/oschwartz10612/poppler-windows

# 5. Lancez l'application
python run_web.py
```

</details>

## 📖 Utilisation

1. **🚀 Lancez l'application** : `python run_web.py`
2. **🌐 Ouvrez votre navigateur** : http://localhost:5000
3. **📄 Glissez-déposez votre PDF** ou cliquez pour sélectionner
4. **⚙️ Configurez** : Format (PNG/JPEG/TIFF) et qualité (DPI)
5. **🎯 Convertissez** et téléchargez le ZIP avec vos images !



## 🏗️ Architecture

```
pdf-magic-converter/
├── 🐍 app.py                 # Backend Flask + API REST
├── 🌐 templates/
│   └── index.html            # Interface web moderne
├── 📁 static/                # Assets statiques
├── 📦 uploads/               # Fichiers temporaires
├── 📤 outputs/               # Images converties
├── ⚙️ requirements.txt       # Dépendances Python
├── 🚀 run_web.py            # Point d'entrée
├── 🔧 setup.sh              # Installation auto
└── 📚 README.md             # Documentation
```

### Stack Technique Détaillée

**Backend (Python)**
- **Flask** : Framework web léger et flexible
- **pdf2image** : Conversion PDF → Images via Poppler
- **Pillow** : Traitement et optimisation d'images
- **Werkzeug** : Gestion sécurisée des uploads

**Frontend (Web)**
- **HTML5** : Structure sémantique moderne
- **Tailwind CSS** : Framework CSS utility-first
- **Vanilla JavaScript** : Interactions natives performantes
- **Font Awesome** : Icônes vectorielles

**Infrastructure**
- **API REST** : Endpoints structurés
- **UUID** : Identification unique des sessions
- **ZIP** : Compression automatique des résultats

## 🎨 Formats & Qualités Supportés

| Format | Extension | Qualité | Usage Recommandé |
|--------|-----------|---------|------------------|
| **PNG** | `.png` | Lossless | Documents, logos, texte |
| **JPEG** | `.jpg` | High | Photos, images complexes |
| **TIFF** | `.tiff` | Maximum | Archivage, impression pro |

| Qualité | DPI | Usage |
|---------|-----|-------|
| **Web** | 150 | Affichage écran |
| **Standard** | 300 | Usage général |
| **Print** | 600 | Impression haute qualité |

## 🔧 Configuration Avancée

### Variables d'Environnement

```bash
# Qualité par défaut
export PDF_DEFAULT_DPI=300
export PDF_DEFAULT_FORMAT=PNG

# Limites
export MAX_FILE_SIZE=100MB
export MAX_PAGES=50

# Serveur
export FLASK_HOST=127.0.0.1
export FLASK_PORT=5000
```

### API Endpoints

```bash
# Vérification des dépendances
GET /api/check-dependencies

# Upload de fichier
POST /api/upload

# Conversion
POST /api/convert
{
  "conversion_id": "uuid",
  "format": "PNG|JPEG|TIFF",
  "dpi": 300
}

# Téléchargement
GET /api/download/{conversion_id}

# Nettoyage
DELETE /api/cleanup/{conversion_id}
```

## 🧪 Tests

```bash
# Installation des dépendances de test
pip install pytest pytest-flask

# Lancement des tests
pytest tests/ -v

# Tests avec couverture
pytest --cov=app tests/
```

## 🔒 Sécurité

- ✅ **Validation des fichiers** : Seuls les PDFs sont acceptés
- ✅ **Limitation de taille** : 100MB maximum par défaut
- ✅ **Noms sécurisés** : `secure_filename()` pour éviter les attaques
- ✅ **Sessions isolées** : UUID uniques pour chaque conversion
- ✅ **Nettoyage automatique** : Suppression des fichiers temporaires
- ✅ **Pas de persistance** : Aucun fichier n'est conservé

## 📊 Performance

**Benchmarks typiques :**
- PDF 10 pages → ~30 secondes (300 DPI)
- PDF 50 pages → ~2-3 minutes (300 DPI)
- Mémoire : ~50-100 MB par conversion
- Formats optimaux : PDF jusqu'à 200 pages

## 🤝 Contribution

Les contributions sont les bienvenues ! 

1. **Fork** le projet
2. **Créez** votre branche : `git checkout -b feature/amazing-feature`
3. **Committez** : `git commit -m 'Add amazing feature'`
4. **Pushez** : `git push origin feature/amazing-feature`
5. **Ouvrez** une Pull Request

### Standards de Code

- **Formatage** : Black (`black app.py`)
- **Linting** : Flake8 (`flake8 app.py`)
- **Documentation** : Docstrings obligatoires
- **Tests** : Couverture > 80%

## 🐛 Issues & Support


## 📋 Roadmap

- [ ] 🌍 **Internationalisation** (i18n)
- [ ] 🔐 **Authentification** utilisateur
- [ ] ☁️ **Déploiement** cloud (Heroku, Vercel)
- [ ] 📱 **App mobile** (React Native)
- [ ] 🤖 **OCR** intégré
- [ ] 🎨 **Thèmes** personnalisables
- [ ] 📈 **Analytics** de conversion
- [ ] 🔄 **Conversion batch** avancée





- [pdf2image](https://github.com/Belval/pdf2image) - Conversion PDF excellente
- [Pillow](https://python-pillow.org/) - Traitement d'images Python
- [Flask](https://flask.palletsprojects.com/) - Framework web minimaliste
- [Tailwind CSS](https://tailwindcss.com/) - Framework CSS moderne
- [Poppler](https://poppler.freedesktop.org/) - Backend PDF robuste

