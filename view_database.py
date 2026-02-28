#!/usr/bin/env python3
"""
Script to view database contents in a readable format
"""
import sqlite3
import os

def view_database():
    """Display all database contents"""
    db_path = 'missing_persons.db'
    
    if not os.path.exists(db_path):
        print("❌ Database file not found!")
        return
    
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    
    print("=" * 80)
    print("📊 DATABASE STRUCTURE")
    print("=" * 80)
    
    # Get table names
    c.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = c.fetchall()
    print(f"\n📋 Tables: {[t[0] for t in tables]}\n")
    
    # View missing_persons table
    print("=" * 80)
    print("👤 MISSING PERSONS TABLE")
    print("=" * 80)
    c.execute('SELECT COUNT(*) FROM missing_persons')
    count = c.fetchone()[0]
    print(f"Total records: {count}\n")
    
    if count > 0:
        c.execute('SELECT * FROM missing_persons')
        persons = c.fetchall()
        for person in persons:
            print(f"ID: {person[0]}")
            print(f"  Name: {person[1]}")
            print(f"  Age: {person[2]}")
            print(f"  Gender: {person[3]}")
            print(f"  Last Seen: {person[4]}")
            print(f"  Contact: {person[5]}")
            print(f"  Description: {person[6]}")
            print(f"  Image Path: {person[7]}")
            print(f"  Date Reported: {person[8]}")
            print(f"  Status: {person[9]}")
            print("-" * 80)
    else:
        print("No records found.")
    
    # View matches table
    print("\n" + "=" * 80)
    print("🔍 MATCHES TABLE")
    print("=" * 80)
    c.execute('SELECT COUNT(*) FROM matches')
    count = c.fetchone()[0]
    print(f"Total matches: {count}\n")
    
    if count > 0:
        c.execute('SELECT * FROM matches')
        matches = c.fetchall()
        for match in matches:
            print(f"Match ID: {match[0]}")
            print(f"  Missing Person ID: {match[1]}")
            print(f"  Matched Image: {match[2]}")
            print(f"  Confidence: {match[3]:.2%}")
            print(f"  Date Matched: {match[4]}")
            print("-" * 80)
    else:
        print("No matches found.")
    
    # View users table
    print("\n" + "=" * 80)
    print("👥 USERS TABLE")
    print("=" * 80)
    c.execute('SELECT COUNT(*) FROM users')
    count = c.fetchone()[0]
    print(f"Total users: {count}\n")
    
    if count > 0:
        c.execute('SELECT * FROM users')
        users = c.fetchall()
        for user in users:
            print(f"User ID: {user[0]}")
            print(f"  Email: {user[1]}")
            print(f"  Name: {user[2]}")
            print(f"  Phone: {user[3]}")
            print("-" * 80)
    else:
        print("No users registered.")
    
    conn.close()
    
    print("\n" + "=" * 80)
    print("📁 FILE STORAGE")
    print("=" * 80)
    
    # Check uploaded images
    uploads_folder = 'static/uploads'
    if os.path.exists(uploads_folder):
        files = [f for f in os.listdir(uploads_folder) if os.path.isfile(os.path.join(uploads_folder, f))]
        print(f"\n📸 Uploaded Images ({len(files)}):")
        for f in files[:10]:  # Show first 10
            print(f"  - {f}")
        if len(files) > 10:
            print(f"  ... and {len(files) - 10} more")
    else:
        print("\n📸 Uploaded Images: Folder not found")
    
    # Check database images
    db_folder = 'static/database_images'
    if os.path.exists(db_folder):
        files = [f for f in os.listdir(db_folder) if os.path.isfile(os.path.join(db_folder, f))]
        print(f"\n🗄️  Database Images ({len(files)}):")
        for f in files:
            print(f"  - {f}")
    else:
        print("\n🗄️  Database Images: Folder not found")

if __name__ == '__main__':
    view_database()

