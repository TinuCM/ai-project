import sqlite3
import sys
from datetime import datetime

def view_users():
    """View all users in the database"""
    try:
        conn = sqlite3.connect('backend/kitchen.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get all users
        cursor.execute('SELECT id, full_name, email, password, created_at FROM users ORDER BY created_at DESC')
        users = cursor.fetchall()
        
        if not users:
            print("\n📭 No users found in the database.")
            print("   Sign up a new user to see data here.\n")
        else:
            print("\n" + "="*70)
            print("👥 USERS IN DATABASE")
            print("="*70)
            print(f"\nTotal users: {len(users)}\n")
            print("-"*70)
            
            for user in users:
                print(f"ID:        {user['id']}")
                print(f"Name:      {user['full_name']}")
                print(f"Email:     {user['email']}")
                print(f"Password:  {user['password']} (hashed with bcrypt)")
                print(f"Created:   {user['created_at']}")
                print("-"*70)
            
            print("\nℹ️  Note: Passwords are hashed using bcrypt for security.")
            print("   The original password cannot be recovered from the hash.\n")
            
            print()
        
        conn.close()
        
    except sqlite3.Error as e:
        print(f"\n❌ Database error: {e}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        sys.exit(1)

if __name__ == '__main__':
    view_users()

