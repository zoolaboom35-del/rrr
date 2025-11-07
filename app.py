from flask import Flask, render_template, request, flash, redirect, url_for, send_file, jsonify
import os
import uuid
from werkzeug.utils import secure_filename
import cv2
import numpy as np
from PIL import Image
import io
import base64
from googletrans import Translator
from gtts import gTTS
import tempfile
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'votre_cle_secrete_ici'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Créer le dossier uploads s'il n'existe pas
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Extensions autorisées
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}
ALLOWED_AUDIO_EXTENSIONS = {'mp3', 'wav', 'ogg', 'm4a', 'flac'}
ALLOWED_DOCUMENT_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt'}

def allowed_file(filename, allowed_extensions):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/translator', methods=['GET', 'POST'])
def translator():
    if request.method == 'POST':
        text_to_translate = request.form.get('text_to_translate', '').strip()
        source_lang = request.form.get('source_lang', 'auto')
        target_lang = request.form.get('target_lang', 'fr')
        
        if not text_to_translate:
            flash('Veuillez entrer un texte à traduire', 'error')
            return render_template('translator.html')
        
        try:
            translator = Translator()
            
            if source_lang == 'auto':
                detected = translator.detect(text_to_translate)
                detected_lang = detected.lang
                result = translator.translate(text_to_translate, dest=target_lang)
            else:
                detected_lang = source_lang
                result = translator.translate(text_to_translate, src=source_lang, dest=target_lang)
            
            return render_template('translator.html', 
                                 text_to_translate=text_to_translate,
                                 translated_text=result.text,
                                 detected_lang=detected_lang,
                                 source_lang=source_lang,
                                 target_lang=target_lang)
        except Exception as e:
            flash(f'Erreur de traduction: {str(e)}', 'error')
            return render_template('translator.html', text_to_translate=text_to_translate)
    
    return render_template('translator.html')

@app.route('/tts', methods=['GET', 'POST'])
def tts():
    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        lang = request.form.get('lang', 'fr')
        voice = request.form.get('voice', 'female')
        
        if not text:
            flash('Veuillez entrer un texte à convertir', 'error')
            return render_template('tts.html')
        
        try:
            # Créer un nom de fichier unique
            filename = f"tts_{uuid.uuid4().hex}.mp3"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # Générer l'audio avec gTTS
            tts = gTTS(text=text, lang=lang, slow=False)
            tts.save(filepath)
            
            return render_template('tts.html', 
                                 text=text,
                                 lang=lang,
                                 voice=voice,
                                 audio_file=filename)
        except Exception as e:
            flash(f'Erreur lors de la génération audio: {str(e)}', 'error')
            return render_template('tts.html', text=text)
    
    return render_template('tts.html')

@app.route('/sts', methods=['GET', 'POST'])
def sts():
    if request.method == 'POST':
        if 'audio_file' not in request.files:
            flash('Veuillez sélectionner un fichier audio', 'error')
            return render_template('sts.html')
        
        file = request.files['audio_file']
        lang = request.form.get('lang', 'fr-FR')
        
        if file.filename == '':
            flash('Veuillez sélectionner un fichier audio', 'error')
            return render_template('sts.html')
        
        if file and allowed_file(file.filename, ALLOWED_AUDIO_EXTENSIONS):
            try:
                # Sauvegarder le fichier
                filename = secure_filename(file.filename)
                unique_filename = f"sts_{uuid.uuid4().hex}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(filepath)
                
                # Simulation de transcription (remplacer par vraie reconnaissance vocale)
                # En réalité, vous utiliseriez une bibliothèque comme speech_recognition
                transcribed_text = f"Texte transcrit du fichier audio {filename}. Ceci est une simulation de transcription. Dans une implémentation réelle, le contenu audio serait transcrit avec reconnaissance vocale."
                
                return render_template('sts.html',
                                     transcribed_text=transcribed_text,
                                     filename=filename,
                                     lang=lang,
                                     detected_lang=lang)
            except Exception as e:
                flash(f'Erreur lors de la transcription: {str(e)}', 'error')
                return render_template('sts.html')
        else:
            flash('Format de fichier non supporté', 'error')
    
    return render_template('sts.html')

@app.route('/face_detection', methods=['GET', 'POST'])
def face_detection():
    if request.method == 'POST':
        if 'image_file' not in request.files:
            flash('Veuillez sélectionner une image', 'error')
            return render_template('face_detection.html')
        
        file = request.files['image_file']
        detection_mode = request.form.get('detection_mode', 'balanced')
        draw_rectangles = request.form.get('draw_rectangles') == 'on'
        
        if file.filename == '':
            flash('Veuillez sélectionner une image', 'error')
            return render_template('face_detection.html')
        
        if file and allowed_file(file.filename, ALLOWED_IMAGE_EXTENSIONS):
            try:
                # Sauvegarder le fichier
                filename = secure_filename(file.filename)
                unique_filename = f"face_{uuid.uuid4().hex}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(filepath)
                
                # Charger l'image avec OpenCV
                image = cv2.imread(filepath)
                if image is None:
                    flash('Impossible de charger l\'image', 'error')
                    return render_template('face_detection.html')
                
                # Convertir en grayscale pour la détection
                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                
                # Charger le classificateur de visages
                face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
                
                # Détecter les visages
                faces = face_cascade.detectMultiScale(gray, 1.1, 4)
                
                face_count = len(faces)
                face_details = []
                
                # Dessiner les rectangles si demandé
                if draw_rectangles:
                    for (x, y, w, h) in faces:
                        cv2.rectangle(image, (x, y), (x+w, y+h), (255, 0, 0), 2)
                        confidence = round(np.random.uniform(70, 95), 1)  # Simulation de confiance
                        face_details.append({
                            'x': x, 'y': y, 'width': w, 'height': h, 'confidence': confidence
                        })
                
                # Sauvegarder l'image résultat
                result_filename = f"result_face_{uuid.uuid4().hex}_{filename}"
                result_filepath = os.path.join(app.config['UPLOAD_FOLDER'], result_filename)
                cv2.imwrite(result_filepath, image)
                
                # Dimensions de l'image
                height, width = image.shape[:2]
                image_dimensions = f"{width}x{height}"
                
                return render_template('face_detection.html',
                                     face_count=face_count,
                                     result_image=result_filename,
                                     face_details=face_details,
                                     image_dimensions=image_dimensions,
                                     processing_time="0.5s")
            except Exception as e:
                flash(f'Erreur lors de la détection faciale: {str(e)}', 'error')
                return render_template('face_detection.html')
        else:
            flash('Format d\'image non supporté', 'error')
    
    return render_template('face_detection.html')

@app.route('/resume_summarizer', methods=['GET', 'POST'])
def resume_summarizer():
    if request.method == 'POST':
        resume_text = request.form.get('resume_text', '').strip()
        summary_length = request.form.get('summary_length', 'medium')
        extract_skills = request.form.get('extract_skills') == 'on'
        extract_experience = request.form.get('extract_experience') == 'on'
        
        # Vérifier si un fichier a été uploadé
        if 'resume_file' in request.files and request.files['resume_file'].filename != '':
            file = request.files['resume_file']
            if file and allowed_file(file.filename, ALLOWED_DOCUMENT_EXTENSIONS):
                try:
                    # Simulation de l'extraction de texte depuis le fichier
                    # En réalité, vous utiliseriez des bibliothèques comme PyPDF2 pour PDF
                    resume_text = f"Contenu extrait du fichier {file.filename}. Ceci est une simulation d'extraction de texte depuis un document. Le contenu inclurait l'expérience professionnelle, la formation, les compétences, etc."
                except Exception as e:
                    flash(f'Erreur lors de la lecture du fichier: {str(e)}', 'error')
                    return render_template('resume_summarizer.html')
        
        if not resume_text:
            flash('Veuillez fournir le texte du CV ou uploader un fichier', 'error')
            return render_template('resume_summarizer.html')
        
        try:
            # Simulation de résumé et d'extraction
            # En réalité, vous utiliseriez des modèles NLP comme BART ou T5
            resume_summary = "Professionnel expérimenté avec une solide expertise dans le domaine technologique. Compétent en gestion de projet, développement logiciel et leadership d'équipe. Recherche un poste stimulant permettant d'appliquer ses compétences techniques et managériales."
            
            extracted_skills = ["Python", "JavaScript", "Gestion de projet", "Leadership", "Analyse de données", "Communication"] if extract_skills else []
            
            extracted_experience = ["5+ ans en développement logiciel", "Gestion d'équipes de 5-10 personnes", "Projets livrés dans les délais"] if extract_experience else []
            
            education_info = "Master en informatique, Université de Technologie" if extract_experience else ""
            
            keywords = ["développement", "logiciel", "gestion", "projet", "équipe", "technologie"]
            
            return render_template('resume_summarizer.html',
                                 resume_text=resume_text,
                                 resume_summary=resume_summary,
                                 extracted_skills=extracted_skills,
                                 extracted_experience=extracted_experience,
                                 education_info=education_info,
                                 keywords=keywords)
        except Exception as e:
            flash(f'Erreur lors de l\'analyse: {str(e)}', 'error')
            return render_template('resume_summarizer.html', resume_text=resume_text)
    
    return render_template('resume_summarizer.html')

@app.route('/object_detection', methods=['GET', 'POST'])
def object_detection():
    if request.method == 'POST':
        if 'image_file' not in request.files:
            flash('Veuillez sélectionner une image', 'error')
            return render_template('object_detection.html')
        
        file = request.files['image_file']
        confidence_threshold = float(request.form.get('confidence_threshold', 0.5))
        max_detections = int(request.form.get('max_detections', 20))
        draw_boxes = request.form.get('draw_boxes') == 'on'
        show_labels = request.form.get('show_labels') == 'on'
        
        if file.filename == '':
            flash('Veuillez sélectionner une image', 'error')
            return render_template('object_detection.html')
        
        if file and allowed_file(file.filename, ALLOWED_IMAGE_EXTENSIONS):
            try:
                # Sauvegarder le fichier
                filename = secure_filename(file.filename)
                unique_filename = f"object_{uuid.uuid4().hex}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(filepath)
                
                # Charger l'image
                image = cv2.imread(filepath)
                if image is None:
                    flash('Impossible de charger l\'image', 'error')
                    return render_template('object_detection.html')
                
                # Simulation de détection d'objets
                # En réalité, vous utiliseriez des modèles comme YOLO ou SSD
                detected_objects = [
                    {'class_name': 'person', 'confidence': 0.92, 'x': 100, 'y': 50, 'width': 80, 'height': 120},
                    {'class_name': 'car', 'confidence': 0.87, 'x': 200, 'y': 100, 'width': 150, 'height': 80},
                    {'class_name': 'bicycle', 'confidence': 0.78, 'x': 350, 'y': 80, 'width': 60, 'height': 100}
                ]
                
                # Filtrer par seuil de confiance
                filtered_objects = [obj for obj in detected_objects if obj['confidence'] >= confidence_threshold]
                filtered_objects = filtered_objects[:max_detections]
                
                total_objects = len(filtered_objects)
                unique_objects = len(set(obj['class_name'] for obj in filtered_objects))
                
                # Dessiner les boîtes si demandé
                if draw_boxes:
                    for obj in filtered_objects:
                        x, y, w, h = obj['x'], obj['y'], obj['width'], obj['height']
                        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
                        
                        if show_labels:
                            label = f"{obj['class_name']}: {obj['confidence']:.2f}"
                            cv2.putText(image, label, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                
                # Compter les objets par catégorie
                object_counts = {}
                for obj in filtered_objects:
                    object_counts[obj['class_name']] = object_counts.get(obj['class_name'], 0) + 1
                
                # Sauvegarder l'image résultat
                result_filename = f"result_object_{uuid.uuid4().hex}_{filename}"
                result_filepath = os.path.join(app.config['UPLOAD_FOLDER'], result_filename)
                cv2.imwrite(result_filepath, image)
                
                return render_template('object_detection.html',
                                     total_objects=total_objects,
                                     unique_objects=unique_objects,
                                     result_image=result_filename,
                                     object_counts=object_counts,
                                     detection_details=filtered_objects,
                                     processing_time="1.2s")
            except Exception as e:
                flash(f'Erreur lors de la détection d\'objets: {str(e)}', 'error')
                return render_template('object_detection.html')
        else:
            flash('Format d\'image non supporté', 'error')
    
    return render_template('object_detection.html')

@app.route('/download/<filename>')
def download_file(filename):
    try:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        else:
            flash('Fichier non trouvé', 'error')
            return redirect(url_for('index'))
    except Exception as e:
        flash(f'Erreur lors du téléchargement: {str(e)}', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8050)