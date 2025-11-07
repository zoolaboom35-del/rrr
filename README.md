# Application Web Flask d'Intelligence Artificielle

Une application web complète avec interface en français intégrant plusieurs fonctionnalités d'intelligence artificielle.

## 🚀 Fonctionnalités

### 📝 Traducteur Intelligent
- Traduction de texte entre plus de 100 langues
- Détection automatique de la langue source
- Support des langues principales (français, anglais, espagnol, allemand, etc.)

### 🎤 Texte vers Audio (TTS)
- Conversion de texte en audio naturel
- Plusieurs voix disponibles (féminine/masculine)
- Support multilingue
- Contrôle de la vitesse de lecture

### 🎧 Audio vers Texte (STS)
- Transcription automatique de fichiers audio
- Support des formats MP3, WAV, M4A, OGG
- Détection de la langue
- Enregistrement en direct disponible

### 👤 Détection Faciale
- Détection des visages dans les images
- Dessin des rectangles autour des visages détectés
- Informations détaillées sur chaque visage
- Support des formats d'image courants

### 📋 Résumé de CV
- Analyse et résumé automatique de CV
- Extraction des compétences clés
- Identification de l'expérience pertinente
- Support des formats PDF, DOC, DOCX, TXT

### 🔍 Détection d'Objets
- Détection de plus de 80 catégories d'objets
- Visualisation avec boîtes de détection
- Informations de confiance pour chaque objet
- Export des résultats

## 🛠️ Technologies Utilisées

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **IA/Bibliothèques**:
  - OpenCV pour la vision par ordinateur
  - Google Translate pour la traduction
  - gTTS pour la synthèse vocale
  - NumPy et PIL pour le traitement d'images

## 📁 Structure du Projet

```
├── app.py                 # Application Flask principale
├── requirements.txt        # Dépendances Python
├── README.md              # Documentation
├── static/
│   └── css/
│       └── style.css      # Feuille de style principale
├── templates/
│   ├── base.html          # Template de base
│   ├── index.html         # Page d'accueil
│   ├── translator.html    # Page de traduction
│   ├── tts.html           # Page TTS
│   ├── sts.html           # Page STS
│   ├── face_detection.html # Page détection faciale
│   ├── resume_summarizer.html # Page résumé CV
│   └── object_detection.html # Page détection objets
└── static/uploads/        # Fichiers uploadés
```

## 🚀 Installation et Démarrage

### Prérequis
- Python 3.8+
- pip

### Installation
1. Cloner le projet:
```bash
git clone <repository-url>
cd flask-ia-app
```

2. Installer les dépendances:
```bash
pip install -r requirements.txt
```

3. Démarrer l'application:
```bash
python app.py
```

4. Accéder à l'application:
```
http://localhost:8050
```

## 🌐 Interface Utilisateur

L'application dispose d'une interface moderne avec:
- **Sidebar navigation** en français
- **Design responsive** adaptatif
- **Animations fluides** et interactions
- **Messages d'erreur/succès** clairs
- **Téléchargement des résultats**

## 📱 Utilisation

### Navigation
Utilisez la sidebar pour naviguer entre les différentes fonctionnalités:
- Accueil: Vue d'ensemble et accès rapide
- Traducteur: Pour traduire du texte
- Texte vers Audio: Pour générer de l'audio
- Audio vers Texte: Pour transcrire des fichiers audio
- Détection Faciale: Pour analyser des images
- Résumé de CV: Pour analyser des CV
- Détection d'Objets: Pour identifier des objets

### Instructions générales
1. **Upload de fichiers**: Glissez-déposez ou cliquez pour parcourir
2. **Formulaires**: Remplissez les champs requis
3. **Résultats**: Visualisez, copiez ou téléchargez les résultats

## 🔧 Configuration

### Variables d'environnement
- `SECRET_KEY`: Clé secrète Flask
- `UPLOAD_FOLDER`: Dossier pour les fichiers uploadés
- `MAX_CONTENT_LENGTH`: Taille maximale des fichiers (16MB par défaut)

### Personnalisation
- Modifiez `static/css/style.css` pour le design
- Adaptez `templates/` pour l'interface
- Étendez `app.py` pour de nouvelles fonctionnalités

## 🤝 Contribuer

1. Fork le projet
2. Créer une branche (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commit les modifications (`git commit -am 'Ajouter nouvelle fonctionnalité'`)
4. Push vers la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Créer une Pull Request

## 📝 License

Ce projet est sous license MIT.

## 📞 Support

Pour toute question ou problème, veuillez créer une issue sur le repository GitHub.

## 🌟 Fonctionnalités Futures

- [ ] Support de plus de langues pour TTS/STS
- [ ] Intégration de modèles d'IA plus avancés
- [ ] Export en différents formats
- [ ] API REST pour les développeurs
- [ ] Base de données pour historique
- [ ] Authentification des utilisateurs
- [ ] Mode sombre/clair
- [ ] Personnalisation avancée

---

**Développé avec ❤️ en utilisant Flask et Python**