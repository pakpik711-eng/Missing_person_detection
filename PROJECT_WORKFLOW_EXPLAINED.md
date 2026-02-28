# 📚 Complete Project Workflow & Technical Explanation

## 🎯 Project Overview

This is a **Missing Person Detection System** that uses **Face Recognition AI** to match found persons with missing person reports. It consists of:

1. **Web Application** (Flask) - For reporting missing persons
2. **Mobile App** (React Native) - For reporting found persons
3. **Face Recognition Engine** (FaceNet) - For matching faces
4. **Database** (SQLite) - For storing data
5. **Admin Dashboard** - For monitoring matches

---

## 🔄 Complete Workflow

### **Workflow 1: Reporting a Missing Person (Web App)**

```
User fills form on index.html
    ↓
Uploads photo + details (name, age, gender, location, contact)
    ↓
POST /api/report-missing
    ↓
Flask saves image to: static/uploads/Name_YYYYMMDD_HHMMSS.jpg
    ↓
Image copied to: static/database_images/ (for matching)
    ↓
Data saved to SQLite database (missing_persons table)
    ↓
FaceNet extracts face embedding from image
    ↓
Stored in database_images/ folder (as reference image)
    ↓
✅ Missing person registered
```

### **Workflow 2: Reporting a Found Person (Mobile App)**

```
Society member opens React Native app
    ↓
Takes/selects photo of found person
    ↓
App gets GPS location automatically
    ↓
Enters reporter name & contact
    ↓
POST /api/report-found (with image, lat, lon, reporter details)
    ↓
Flask saves image to: static/uploads/found_person_YYYYMMDD_HHMMSS.jpg
    ↓
FaceNet extracts face embedding from found person image
    ↓
Compares with ALL images in static/database_images/
    ↓
Calculates similarity scores using Cosine Similarity
    ↓
If similarity ≥ 0.7 (70%), it's a MATCH
    ↓
Matches saved to database (matches table)
    ↓
Terminal logs created for admin dashboard
    ↓
SMS sent to registered users (if matches found)
    ↓
✅ Results shown in terminal + admin dashboard
```

---

## 🧠 Face Recognition Model: FaceNet

### **What is FaceNet?**

**FaceNet** is a deep learning model developed by Google that:
- Takes a face image as input
- Outputs a **128-dimensional vector** (embedding) that represents the face
- The embedding captures unique facial features in a mathematical form

### **Model Details**

- **Library**: `keras-facenet` (Python package)
- **Input Size**: 160×160 pixels (face cropped and resized)
- **Output**: 128-dimensional embedding vector
- **Pre-trained**: Model is pre-trained on millions of faces

### **How It Works**

```
Original Image (any size)
    ↓
Face Detection (Haar Cascade)
    ↓
Crop face region
    ↓
Resize to 160×160 pixels
    ↓
FaceNet Neural Network
    ↓
128-dimensional embedding vector
    ↓
[0.234, -0.456, 0.789, ..., 0.123]  (128 numbers)
```

### **Why 128 Dimensions?**

- Each dimension represents a facial feature
- Similar faces have similar embeddings
- Different faces have different embeddings
- The model learned these features from training data

---

## 📐 Similarity Formula: Cosine Similarity

### **The Formula**

```python
similarity = (A · B) / (||A|| × ||B||)
```

Where:
- `A` = embedding vector of found person (128 numbers)
- `B` = embedding vector of database person (128 numbers)
- `A · B` = dot product (sum of element-wise multiplication)
- `||A||` = magnitude/norm of vector A
- `||B||` = magnitude/norm of vector B

### **Mathematical Explanation**

```python
# Step 1: Dot Product
dot_product = sum(A[i] × B[i] for i in range(128))

# Step 2: Magnitude of A
magnitude_A = sqrt(sum(A[i]² for i in range(128)))

# Step 3: Magnitude of B
magnitude_B = sqrt(sum(B[i]² for i in range(128)))

# Step 4: Cosine Similarity
similarity = dot_product / (magnitude_A × magnitude_B)
```

### **What Does It Mean?**

- **Similarity = 1.0** (100%): Identical faces
- **Similarity = 0.7** (70%): Very similar (our threshold)
- **Similarity = 0.5** (50%): Somewhat similar
- **Similarity = 0.0** (0%): Completely different

### **Why Cosine Similarity?**

- Measures **angle** between vectors, not distance
- Works well for high-dimensional data (128D)
- Normalized (always between -1 and 1)
- Robust to lighting/angle variations

### **Example Calculation**

```python
# Found person embedding
A = [0.5, 0.3, 0.8, ..., 0.2]  # 128 numbers

# Database person embedding
B = [0.6, 0.2, 0.7, ..., 0.3]  # 128 numbers

# Calculate similarity
similarity = cosine_similarity(A, B)
# Result: 0.85 (85% match)

# If similarity >= 0.7 → MATCH! ✅
```

---

## 💾 Database Storage Format

### **Database: SQLite (`missing_persons.db`)**

SQLite is a **file-based database** (single file, no server needed).

### **Table 1: `missing_persons`**

Stores all missing person reports:

```sql
CREATE TABLE missing_persons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Auto-increment ID
    name TEXT NOT NULL,                     -- Person's name
    age INTEGER,                            -- Age (number)
    gender TEXT,                            -- M/F/Other
    last_seen TEXT,                         -- Location description
    contact TEXT,                           -- Phone/email
    description TEXT,                       -- Additional details
    image_path TEXT,                        -- Path to image file
    date_reported TEXT,                     -- Timestamp
    status TEXT DEFAULT 'missing'           -- missing/found
)
```

**Example Record:**
```
id: 1
name: "John Doe"
age: 25
gender: "M"
last_seen: "Central Park, New York"
contact: "+1234567890"
description: "Wearing blue shirt"
image_path: "static/uploads/John_Doe_20251120_120000.jpg"
date_reported: "2025-11-20 12:00:00"
status: "missing"
```

### **Table 2: `matches`**

Stores face recognition matches:

```sql
CREATE TABLE matches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    missing_person_id INTEGER,              -- Links to missing_persons.id
    matched_image_path TEXT,                -- Path to matched database image
    confidence REAL,                        -- Similarity score (0.0 to 1.0)
    date_matched TEXT                       -- When match was found
)
```

**Example Record:**
```
id: 1
missing_person_id: 1
matched_image_path: "static/database_images/person1.jpg"
confidence: 0.85  (85% match)
date_matched: "2025-11-20 14:30:00"
```

### **Table 3: `users`**

Stores registered users for notifications:

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,             -- Email (unique)
    name TEXT,                               -- User's name
    phone TEXT                               -- Phone number
)
```

### **File Storage**

**Images are NOT stored in database** (databases are for structured data, not files).

Instead:
- **Missing person images**: `static/uploads/Name_YYYYMMDD_HHMMSS.jpg`
- **Database images** (for matching): `static/database_images/person1.jpg`
- **Found person images**: `static/uploads/found_person_YYYYMMDD_HHMMSS.jpg`

**Database only stores:**
- File paths (text)
- Metadata (name, age, etc.)
- Match results (confidence scores)

---

## 👀 How to View the Data

### **Method 1: SQLite Command Line**

```bash
# Open database
sqlite3 missing_persons.db

# View all missing persons
SELECT * FROM missing_persons;

# View all matches
SELECT * FROM matches;

# View with formatting
.mode column
.headers on
SELECT * FROM missing_persons;

# Exit
.quit
```

### **Method 2: Python Script**

```python
import sqlite3

conn = sqlite3.connect('missing_persons.db')
c = conn.cursor()

# Get all missing persons
c.execute('SELECT * FROM missing_persons')
persons = c.fetchall()

for person in persons:
    print(f"ID: {person[0]}")
    print(f"Name: {person[1]}")
    print(f"Age: {person[2]}")
    print(f"Image: {person[7]}")
    print("---")

conn.close()
```

### **Method 3: Web Interface**

1. **View Missing Persons**: `http://localhost:5000` → "View" tab
2. **Admin Dashboard**: `http://localhost:5000/admin` → See all reports and matches

### **Method 4: Database Browser (GUI)**

Use tools like:
- **DB Browser for SQLite** (free, cross-platform)
- **SQLiteStudio** (free)
- **VS Code Extension**: SQLite Viewer

**Steps:**
1. Install DB Browser for SQLite
2. Open `missing_persons.db`
3. Browse tables, run queries, export data

### **Viewing Images**

```bash
# List all uploaded images
ls -la static/uploads/

# List database images
ls -la static/database_images/

# View specific image
# (Open in file manager or image viewer)
```

---

## 🐍 Why Flask is Used

### **What is Flask?**

Flask is a **lightweight Python web framework** for building web applications and APIs.

### **Why Flask for This Project?**

#### **1. Python Integration** ✅
- Face recognition libraries (FaceNet, OpenCV) are Python-based
- Easy to integrate AI models
- Rich ecosystem of ML libraries

#### **2. Simple & Lightweight** ✅
- Minimal setup required
- No complex configuration
- Perfect for prototypes and small projects
- Fast development

#### **3. RESTful API Support** ✅
- Easy to create API endpoints (`/api/report-found`, `/api/report-missing`)
- JSON responses for mobile apps
- CORS support for cross-origin requests

#### **4. File Upload Handling** ✅
- Built-in file upload support
- Easy image processing
- Secure filename handling

#### **5. Template Engine** ✅
- Jinja2 templates for HTML
- Dynamic content rendering
- Easy to create admin dashboards

#### **6. Database Integration** ✅
- Works seamlessly with SQLite
- No additional database server needed
- Simple ORM or raw SQL

#### **7. Development Server** ✅
- Built-in development server
- Hot reload during development
- Easy debugging

### **Flask vs Alternatives**

| Feature | Flask | Django | FastAPI | Node.js |
|---------|-------|--------|---------|---------|
| **Simplicity** | ✅ Very Simple | ❌ Complex | ✅ Simple | ✅ Simple |
| **Python ML** | ✅ Native | ✅ Native | ✅ Native | ❌ No |
| **API Support** | ✅ Good | ✅ Good | ✅ Excellent | ✅ Excellent |
| **File Upload** | ✅ Easy | ✅ Easy | ✅ Easy | ✅ Easy |
| **Learning Curve** | ✅ Easy | ❌ Steep | ✅ Medium | ✅ Medium |
| **Best For** | Small apps | Large apps | APIs | Real-time |

**Flask is perfect for this project because:**
- ✅ Quick to set up
- ✅ Python-based (matches our AI stack)
- ✅ Handles file uploads easily
- ✅ Simple API endpoints
- ✅ No over-engineering

---

## 📊 Data Flow Diagram

```
┌─────────────────┐
│  Mobile App     │
│  (React Native) │
└────────┬────────┘
         │ POST /api/report-found
         │ (image, lat, lon, reporter)
         ↓
┌─────────────────┐
│  Flask Server   │
│  (app.py)       │
└────────┬────────┘
         │
         ├─→ Save image → static/uploads/
         │
         ├─→ FaceNet Model
         │   ├─→ Extract embedding (128D vector)
         │   └─→ Compare with database_images/
         │
         ├─→ Cosine Similarity
         │   └─→ Calculate match scores
         │
         ├─→ SQLite Database
         │   ├─→ Save to matches table
         │   └─→ Update missing_persons
         │
         ├─→ Terminal Logs
         │   └─→ Store in deque (for admin)
         │
         └─→ SMS Sender
             └─→ Send alerts to users
```

---

## 🔍 Technical Stack Summary

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Backend** | Flask (Python) | Web server & API |
| **Face Recognition** | FaceNet (keras-facenet) | Extract face embeddings |
| **Image Processing** | OpenCV, PIL | Face detection & preprocessing |
| **Similarity** | NumPy (Cosine Similarity) | Calculate match scores |
| **Database** | SQLite | Store data (missing persons, matches) |
| **Frontend** | HTML/CSS/JavaScript | Web interface |
| **Mobile** | React Native (Expo) | Mobile app |
| **SMS** | Email-to-SMS Gateway | Send notifications |

---

## 🎓 Key Concepts Explained

### **1. Face Embedding**
- A **128-dimensional vector** that represents a face
- Similar faces → similar embeddings
- Different faces → different embeddings
- Extracted by FaceNet neural network

### **2. Cosine Similarity**
- Measures **angle** between two vectors
- Range: -1 to 1 (we use 0 to 1 for faces)
- Higher value = more similar
- Formula: `(A·B) / (||A|| × ||B||)`

### **3. Threshold (0.7)**
- Minimum similarity to consider a match
- 70% confidence required
- Can be adjusted (lower = more matches, higher = fewer but more accurate)

### **4. SQLite Database**
- File-based database (single `.db` file)
- No server needed
- Perfect for small to medium projects
- Stores structured data (not images)

### **5. Flask Routes**
- `/` → Web interface (index.html)
- `/admin` → Admin dashboard
- `/api/report-missing` → Report missing person
- `/api/report-found` → Report found person
- `/api/terminal-logs` → Get logs for admin
- `/api/send-sms` → Send SMS notification

---

## 🚀 Quick Reference

### **View Database:**
```bash
sqlite3 missing_persons.db
SELECT * FROM missing_persons;
```

### **View Images:**
```bash
ls static/uploads/
ls static/database_images/
```

### **Check Matches:**
```bash
sqlite3 missing_persons.db
SELECT * FROM matches;
```

### **Admin Dashboard:**
```
http://localhost:5000/admin
```

---

**This system combines AI (FaceNet), web development (Flask), mobile apps (React Native), and databases (SQLite) to create a complete missing person detection platform!** 🎯

