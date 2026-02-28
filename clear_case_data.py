#!/usr/bin/env python3
"""
Script to clear uploaded case data from database and uploaded images
Keeps database_images intact (reference images)
"""
import sqlite3
import os
import shutil

def clear_case_data():
    """Clear all case data from database tables and uploaded images"""
    db_path = 'missing_persons.db'
    uploads_folder = 'static/uploads'
    
    if not os.path.exists(db_path):
        print("❌ Database file not found!")
        return
    
    try:
        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        
        # Get counts before deletion
        c.execute('SELECT COUNT(*) FROM missing_persons')
        missing_count = c.fetchone()[0]
        
        c.execute('SELECT COUNT(*) FROM matches')
        matches_count = c.fetchone()[0]
        
        c.execute('SELECT COUNT(*) FROM users')
        users_count = c.fetchone()[0]
        
        # Count uploaded images
        uploaded_files = []
        if os.path.exists(uploads_folder):
            uploaded_files = [f for f in os.listdir(uploads_folder) 
                            if os.path.isfile(os.path.join(uploads_folder, f))]
        
        print(f"📊 Current data:")
        print(f"   - Missing persons: {missing_count}")
        print(f"   - Matches: {matches_count}")
        print(f"   - Users: {users_count}")
        print(f"   - Uploaded images: {len(uploaded_files)}")
        
        # Clear tables
        print("\n🗑️  Clearing data...")
        
        c.execute('DELETE FROM matches')
        print(f"   ✅ Cleared {matches_count} match records")
        
        c.execute('DELETE FROM missing_persons')
        print(f"   ✅ Cleared {missing_count} missing person records")
        
        # Keep users table (optional - uncomment to clear users too)
        # c.execute('DELETE FROM users')
        # print(f"   ✅ Cleared {users_count} user records")
        
        conn.commit()
        conn.close()
        
        # Clear uploaded images
        if os.path.exists(uploads_folder) and uploaded_files:
            print(f"\n🗑️  Clearing uploaded images...")
            for filename in uploaded_files:
                file_path = os.path.join(uploads_folder, filename)
                try:
                    os.remove(file_path)
                    print(f"   ✅ Deleted: {filename}")
                except Exception as e:
                    print(f"   ⚠️  Could not delete {filename}: {str(e)}")
            print(f"   ✅ Cleared {len(uploaded_files)} uploaded image(s)")
        else:
            print(f"\n📁 No uploaded images to clear")
        
        print(f"\n✅ Successfully cleared all case data!")
        print(f"📁 Database images in static/database_images/ are kept intact")
        print(f"👤 Users table is kept intact")
        
    except Exception as e:
        print(f"❌ Error clearing data: {str(e)}")

if __name__ == '__main__':
    clear_case_data()

