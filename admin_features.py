import time
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from config import console

def admin_menu(db):
    while True:
        console.clear()
        console.rule("[bold red]👑 ADMIN DASHBOARD[/bold red]")
        
        # Dashboard Stats
        total_orders = len(db.data['orders'])
        revenue = db.data['revenue']
        
        # Analytics Calculation
        type_revenue = {"Veg": 0, "Non-Veg": 0}
        total_items_sold = 0
        for order in db.data['orders']:
            for item in order['items']:
                total_items_sold += item['qty']
                # Finding type for revenue split
                recipe = next((r for r in db.data['recipes'] if r['name'] == item['name']), None)
                if recipe:
                    type_revenue[recipe['type']] += item['price']

        # Main Stats Grid
        grid = Table.grid(expand=True)
        grid.add_column()
        grid.add_column()
        grid.add_column()
        grid.add_row(
            Panel(f"[bold green]₹{revenue:,.2f}[/bold green]", title="Total Revenue"),
            Panel(f"[bold blue]{total_orders}[/bold blue]", title="Total Orders"),
            Panel(f"[bold magenta]{total_items_sold}[/bold magenta]", title="Servings Sold")
        )
        console.print(grid)

        # Analytical View
        analysis_table = Table.grid(expand=True, padding=1)
        analysis_table.add_column()
        analysis_table.add_column()

        # Type Breakdown
        breakdown_table = Table(title="Revenue Split", box=None)
        breakdown_table.add_column("Type", style="cyan")
        breakdown_table.add_column("Revenue", style="green")
        for r_type, rev in type_revenue.items():
            breakdown_table.add_row(r_type, f"₹{rev:,.2f}")
        
        # Top Selling
        top_selling = sorted(db.data['recipes'], key=lambda x: x.get('popularity', 0), reverse=True)[:3]
        top_table = Table(title="Top Sellers", box=None)
        top_table.add_column("Item", style="bold")
        top_table.add_column("Sales", style="magenta")
        for r in top_selling:
            if r.get('popularity', 0) > 0:
                top_table.add_row(r['name'], str(r['popularity']))

        analysis_table.add_row(
            Panel(breakdown_table, title="Demographics", border_style="dim"),
            Panel(top_table, title="Performance", border_style="dim")
        )
        console.print(analysis_table)

        print("\n1. Add New Recipe")
        print("2. Delete Recipe")
        print("3. View All Recipes")
        print("4. View All Orders")
        print("5. Back to Main Menu")

        choice = Prompt.ask("\nSelect Option", choices=["1", "2", "3", "4", "5"])

        if choice == "1":
            # Add Recipe (Simplified for demo)
            new_id = len(db.data['recipes']) + 100 # safe ID
            name = Prompt.ask("Recipe Name")
            r_type = Prompt.ask("Type", choices=["Veg", "Non-Veg"])
            
            # Simple Ingredient add for demo
            base_cost = IntPrompt.ask("Estimated Base Cost (₹)")
            
            db.data['recipes'].append({
                "id": new_id, 
                "name": name, 
                "type": r_type, 
                "ingredients": [{"item": "Base Mix", "qty": 1, "cost": base_cost}],
                "nutrients": {},
                "popularity": 0
            })
            db.save_data()
            console.print("[green]Recipe Added![/green]")
            time.sleep(1)

        elif choice == "2":
            del_id = IntPrompt.ask("Enter ID to delete")
            db.data['recipes'] = [r for r in db.data['recipes'] if r['id'] != del_id]
            db.save_data()
            console.print("[red]Recipe Deleted![/red]")
            time.sleep(1)

        elif choice == "3":
            # --- VIEW ALL RECIPES ---
            table = Table(title="📜 All Recipes in Database")
            table.add_column("ID", style="cyan", justify="right")
            table.add_column("Name", style="bold")
            table.add_column("Type")
            table.add_column("Base Cost", style="green")
            
            for r in db.data['recipes']:
                # Calculate cost on the fly
                cost = sum(i['cost'] for i in r['ingredients'])
                table.add_row(str(r['id']), r['name'], r['type'], f"₹{cost}")
            
            console.print(table)
            Prompt.ask("\nPress Enter to continue")

        elif choice == "4":
            table = Table(title="Order History")
            table.add_column("User"); table.add_column("Total"); table.add_column("Date")
            for o in db.data['orders']:
                table.add_row(o['user'], f"₹{o['total']}", o['date'])
            console.print(table)
            Prompt.ask("Press Enter to continue")

        elif choice == "5":
            break
