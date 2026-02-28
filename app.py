from collections import deque
from flask import Flask, render_template, request, jsonify, url_for
from flask_cors import CORS
import sqlite3
import json
import os
from datetime import datetime
from face_recognition import FaceRecognizer
from email_sender import EmailSender
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'static/uploads'
DATABASE_FOLDER = 'static/database_images'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['DATABASE_FOLDER'] = DATABASE_FOLDER

# Create folders if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(DATABASE_FOLDER, exist_ok=True)

# Initialize face recognizer and email sender
face_recognizer = FaceRecognizer()
email_sender = EmailSender()
terminal_logs = deque(maxlen=100)

def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect('missing_persons.db')
    c = conn.cursor()
    
    # Missing persons table
    c.execute('''CREATE TABLE IF NOT EXISTS missing_persons
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL,
                  age INTEGER,
                  gender TEXT,
                  last_seen TEXT,
                  contact TEXT,
                  description TEXT,
                  image_path TEXT,
                  date_reported TEXT,
                  status TEXT DEFAULT 'missing')''')
    
    # Users table (for notifications)
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  email TEXT UNIQUE NOT NULL,
                  name TEXT,
                  phone TEXT)''')
    
    # Matches table
    c.execute('''CREATE TABLE IF NOT EXISTS matches
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  missing_person_id INTEGER,
                  matched_image_path TEXT,
                  confidence REAL,
                  date_matched TEXT,
                  FOREIGN KEY (missing_person_id) REFERENCES missing_persons (id))''')
    
    conn.commit()
    conn.close()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admin')
def admin():
    """Admin dashboard to view terminal logs and matches"""
    return render_template('admin.html')

@app.route('/api/report-missing', methods=['POST'])
def report_missing():
    """Report a missing person"""
    try:
        # Get form data
        name = request.form.get('name')
        age = request.form.get('age')
        gender = request.form.get('gender')
        last_seen = request.form.get('last_seen')
        contact = request.form.get('contact')
        description = request.form.get('description')
        
        # Handle image upload
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg")
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Save to database
            conn = sqlite3.connect('missing_persons.db')
            c = conn.cursor()
            c.execute('''INSERT INTO missing_persons 
                        (name, age, gender, last_seen, contact, description, image_path, date_reported)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                     (name, age, gender, last_seen, contact, description, filepath, 
                      datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
            person_id = c.lastrowid
            conn.commit()
            conn.close()
            
            # # Send notifications to all users
            # send_notifications_to_users(person_id, name, age, gender, last_seen, filepath)
            
            # # Send to hospitals, police stations, and NGOs
            # send_to_authorities(name, age, gender, last_seen, description, contact, filepath)
            
            # Start face recognition search
            matches = face_recognizer.search_database(filepath, app.config['DATABASE_FOLDER'])
            
            if matches:
                # Save matches and notify parents
                for match in matches:
                    save_match(person_id, match['path'], match['confidence'])
                
                notify_parents_of_match(contact, name, matches)
            
            return jsonify({
                'success': True,
                'message': 'Missing person reported successfully',
                'person_id': person_id,
                'matches_found': len(matches) if matches else 0
            })
        
        return jsonify({'error': 'Invalid file type'}), 400
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/register-user', methods=['POST'])
def register_user():
    """Register a user for notifications"""
    try:
        data = request.json
        email = data.get('email')
        name = data.get('name')
        phone = data.get('phone')
        
        conn = sqlite3.connect('missing_persons.db')
        c = conn.cursor()
        c.execute('INSERT OR IGNORE INTO users (email, name, phone) VALUES (?, ?, ?)',
                 (email, name, phone))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'User registered successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/missing-persons', methods=['GET'])
def get_missing_persons():
    """Get all missing persons"""
    try:
        conn = sqlite3.connect('missing_persons.db')
        c = conn.cursor()
        c.execute('SELECT * FROM missing_persons WHERE status = "missing" ORDER BY date_reported DESC')
        persons = c.fetchall()
        conn.close()
        
        result = []
        for p in persons:
            result.append({
                'id': p[0],
                'name': p[1],
                'age': p[2],
                'gender': p[3],
                'last_seen': p[4],
                'contact': p[5],
                'description': p[6],
                'image_path': p[7],
                'date_reported': p[8],
                'status': p[9]
            })
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def send_notifications_to_users(person_id, name, age, gender, last_seen, image_path):
    """Send notifications to all registered users"""
    conn = sqlite3.connect('missing_persons.db')
    c = conn.cursor()
    c.execute('SELECT email, name FROM users')
    users = c.fetchall()
    conn.close()
    
    for user in users:
        email_sender.send_missing_alert(
            user[0], user[1], name, age, gender, last_seen, image_path
        )

def send_to_authorities(name, age, gender, last_seen, description, contact, image_path):
    """Send missing person info to hospitals, police stations, and NGOs"""
    # Load email lists
    with open('hospitals.json', 'r') as f:
        hospitals = json.load(f)
    
    with open('police_stations.json', 'r') as f:
        police_stations = json.load(f)
    
    with open('ngos.json', 'r') as f:
        ngos = json.load(f)
    
    # Send to all authorities
    all_emails = hospitals + police_stations + ngos
    for authority in all_emails:
        email_sender.send_to_authority(
            authority['email'], authority['name'], 
            name, age, gender, last_seen, description, contact, image_path
        )

def save_match(person_id, matched_image_path, confidence):
    """Save a face match to database"""
    conn = sqlite3.connect('missing_persons.db')
    c = conn.cursor()
    c.execute('''INSERT INTO matches (missing_person_id, matched_image_path, confidence, date_matched)
                VALUES (?, ?, ?, ?)''',
             (person_id, matched_image_path, confidence, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
    conn.commit()
    conn.close()

def notify_parents_of_match(contact, name, matches):
    """Notify parents when a match is found"""
    email_sender.send_match_notification(contact, name, matches)

@app.route('/api/report-found', methods=['POST'])
def report_found():
    """Android app endpoint: Report a found person with location"""
    try:
        # Validate image
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        # Get form data
        lat = request.form.get('lat')
        lon = request.form.get('lon')
        reporter_name = request.form.get('reporter_name')
        reporter_contact = request.form.get('reporter_contact')
        
        if not all([lat, lon, reporter_name, reporter_contact]):
            return jsonify({'error': 'Missing required fields: lat, lon, reporter_name, reporter_contact'}), 400
        
        if file and allowed_file(file.filename):
            # Save found person image
            filename = secure_filename(f"found_person_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg")
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Run face recognition search
            matches = face_recognizer.search_database(filepath, app.config['DATABASE_FOLDER'])
            
            # Get image URLs for admin dashboard
            photo_url = url_for('static', filename=filepath.replace('static/', ''))
            matched_image_urls = []
            if matches:
                for match in matches:
                    matched_path = match['path'].replace('static/', '')
                    matched_image_urls.append({
                        'url': url_for('static', filename=matched_path),
                        'path': match['path'],
                        'confidence': match['confidence']
                    })
            
            # Create log entry for admin dashboard
            log_entry = {
                'title': f'Found Person Report - {reporter_name}',
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'content': f"Reporter: {reporter_name}\nContact: {reporter_contact}\nLocation: {lat}, {lon}\nMatches: {len(matches) if matches else 0}",
                'metadata': {
                    'reporter': reporter_name,
                    'contact': reporter_contact,
                    'location': {'lat': lat, 'lon': lon},
                    'photo_url': photo_url,
                    'photo_path': filepath,
                    'reported_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'matches': [
                        {
                            'path': match['path'],
                            'confidence': match['confidence'],
                            'image_url': url_for('static', filename=match['path'].replace('static/', ''))
                        }
                        for match in matches
                    ] if matches else []
                }
            }
            terminal_logs.appendleft(log_entry)  # Add to front (newest first)
            
            # Print to terminal for society members to see
            print("\n" + "="*80)
            print("🔔 FOUND PERSON REPORT - ANDROID APP")
            print("="*80)
            print(f"📱 Reporter: {reporter_name}")
            print(f"📞 Contact: {reporter_contact}")
            print(f"📍 Location: Latitude {lat}, Longitude {lon}")
            print(f"🖼️  Photo saved: {filepath}")
            print(f"⏰ Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            if matches:
                print(f"\n✅ {len(matches)} MATCH(ES) FOUND:")
                print("-" * 80)
                for idx, match in enumerate(matches, 1):
                    print(f"\n  Match #{idx}")
                    print(f"    Path: {match['path']}")
                    print(f"    Confidence: {match['confidence']:.2%}")
                print("-" * 80)
            else:
                print("\n❌ No matches found in database")
            
            print("="*80 + "\n")
            
            return jsonify({
                'success': True,
                'message': 'Found person reported successfully',
                'matches_found': len(matches) if matches else 0,
                'matches': matches if matches else []
            })
        
        return jsonify({'error': 'Invalid file type. Allowed: png, jpg, jpeg'}), 400
        
    except Exception as e:
        print(f"❌ Error in /api/report-found: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/terminal-logs', methods=['GET'])
def get_terminal_logs():
    """Get terminal logs for admin dashboard"""
    try:
        logs = list(terminal_logs)  # Convert deque to list
        return jsonify(logs)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/send-sms', methods=['POST'])
def send_sms():
    """Send SMS to a phone number"""
    try:
        data = request.json
        log_id = data.get('log_id')  # Index in terminal_logs
        to_phone = data.get('to_phone', '+917010060078')  # Default demo number
        from_phone = data.get('from_phone', '+918248708548')  # Your number
        
        # Get log entry
        if log_id is None or log_id >= len(terminal_logs):
            return jsonify({'error': 'Invalid log ID'}), 400
        
        log_entry = list(terminal_logs)[log_id]
        meta = log_entry.get('metadata', {})
        
        # Build SMS message
        message = f"🔔 MATCH FOUND!\n\n"
        if meta.get('matches'):
            match = meta['matches'][0]  # Get first match
            message += f"Missing Person Match Found\n"
            message += f"Confidence: {match.get('confidence', 0) * 100:.1f}%\n\n"
        message += f"📍 Location:\n"
        if meta.get('location'):
            maps_link = f"https://www.google.com/maps?q={meta['location']['lat']},{meta['location']['lon']}"
            message += f"{maps_link}\n\n"
        message += f"👤 Found by: {meta.get('reporter', 'Unknown')}\n"
        message += f"📞 Reporter Contact: {meta.get('contact', 'N/A')}\n"
        if meta.get('photo_url'):
            base_url = request.host_url.rstrip('/')
            full_image_url = f"{base_url}{meta['photo_url']}"
            message += f"\n🖼️ Image: {full_image_url}\n"
        message += f"\nPlease verify and contact authorities if confirmed."
        
        # Send SMS
        success = simple_sms.send_sms(to_phone, message, from_phone)
        
        if success:
            return jsonify({
                'success': True,
                'message': f'SMS sent to {to_phone}',
                'to_phone': to_phone
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to send SMS'
            }), 500
            
    except Exception as e:
        print(f"❌ Error sending SMS: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_db()
    print("🚀 Missing Person Finder is starting...")
    print("📍 Server running at: http://0.0.0.0:5000 (use your LAN IP on devices)")
    app.run(debug=True, host='0.0.0.0', port=5000)