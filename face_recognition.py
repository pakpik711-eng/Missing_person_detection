import os
import numpy as np
from PIL import Image
import cv2
from keras_facenet import FaceNet

class FaceRecognizer:
    def __init__(self, threshold=0.7):
        """Initialize FaceNet model"""
        print("Loading FaceNet model...")
        self.model = FaceNet()
        self.threshold = threshold  # Similarity threshold
        print("FaceNet model loaded successfully!")
    
    def preprocess_image(self, image_path):
        """Preprocess image for FaceNet"""
        try:
            # Load image
            img = cv2.imread(image_path)
            if img is None:
                return None
            
            # Convert BGR to RGB
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            
            # Detect face using Haar Cascade
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            faces = face_cascade.detectMultiScale(img, 1.1, 4)
            
            if len(faces) == 0:
                print(f"No face detected in {image_path}")
                return None
            
            # Get the first face
            x, y, w, h = faces[0]
            face = img[y:y+h, x:x+w]
            
            # Resize to 160x160 for FaceNet
            face = cv2.resize(face, (160, 160))
            
            return face
        except Exception as e:
            print(f"Error preprocessing {image_path}: {str(e)}")
            return None
    
    def get_embedding(self, image_path):
        """Get face embedding from image"""
        face = self.preprocess_image(image_path)
        if face is None:
            return None
        
        # Get embedding
        face = np.expand_dims(face, axis=0)
        embedding = self.model.embeddings(face)
        
        return embedding[0]
    
    def calculate_similarity(self, embedding1, embedding2):
        """Calculate cosine similarity between two embeddings"""
        # Cosine similarity
        similarity = np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))
        return float(similarity)
    
    def search_database(self, query_image_path, database_folder):
        """Search for matching faces in database"""
        print(f"\n🔍 Searching for matches...")
        
        # Get embedding for query image
        query_embedding = self.get_embedding(query_image_path)
        if query_embedding is None:
            print("❌ Could not extract face from query image")
            return []
        
        matches = []
        
        # Search through database images
        if not os.path.exists(database_folder):
            print(f"⚠️ Database folder not found: {database_folder}")
            return matches
        
        database_images = [f for f in os.listdir(database_folder) 
                          if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        
        if len(database_images) == 0:
            print("⚠️ No images found in database folder")
            return matches
        
        print(f"📁 Searching through {len(database_images)} images...")
        
        for img_file in database_images:
            img_path = os.path.join(database_folder, img_file)
            
            # Get embedding for database image
            db_embedding = self.get_embedding(img_path)
            if db_embedding is None:
                continue
            
            # Calculate similarity
            similarity = self.calculate_similarity(query_embedding, db_embedding)
            
            # If similarity is above threshold, it's a match
            if similarity >= self.threshold:
                matches.append({
                    'path': img_path,
                    'filename': img_file,
                    'confidence': round(similarity * 100, 2)
                })
                print(f"✅ Match found: {img_file} (Confidence: {similarity*100:.2f}%)")
        
        # Sort by confidence
        matches.sort(key=lambda x: x['confidence'], reverse=True)
        
        if len(matches) == 0:
            print("❌ No matches found")
        else:
            print(f"\n🎯 Total matches found: {len(matches)}")
        
        return matches

# Test function
if __name__ == "__main__":
    recognizer = FaceRecognizer()
    print("Face Recognition module initialized!")