import sys
import time
from rich.prompt import Prompt

from config import console, ADMIN_PASSWORD
from database import DataManager
from admin_features import admin_menu
from user_features import user_menu

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    db = DataManager()
    
    while True:
        console.clear()
        console.rule("[bold yellow]🥘 The Great Biryani System[/bold yellow]")
        print("\nSelect Role:")
        print("1. Admin Mode (Manage Recipes)")
        print("2. User Mode (Order Food)")
        print("3. Exit System")
        
        role = Prompt.ask("\nChoose", choices=["1", "2", "3"])
        
        if role == "1":
            password = Prompt.ask("\nEnter Admin Password", password=True)
            if password == ADMIN_PASSWORD:
                admin_menu(db)
            else:
                console.print("[bold red]❌ Access Denied: Incorrect Password![/bold red]")
                time.sleep(1)
        elif role == "2":
            user_menu(db)
        elif role == "3":
            console.print("[bold red]Goodbye![/bold red] 👋")
            sys.exit()
