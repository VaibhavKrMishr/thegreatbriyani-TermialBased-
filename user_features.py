import time
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt, Confirm
from rich.progress import track
from config import console

def simulate_payment(amount, method="Card"):
    console.print(f"\n[bold cyan]💳 Processing {method} Payment of ₹{amount:,.2f}...[/bold cyan]")
    time.sleep(1)
    for _ in track(range(10), description=f"Authenticating {method}..."):
        time.sleep(0.05)
    console.print("[bold green]✔ Payment Approved![/bold green]")
    time.sleep(0.5)

def show_receipt(order_details, subtotal, tax, fees):
    console.clear()
    receipt = Table(title="🧾 DIGITAL RECEIPT", show_header=False, box=None, padding=(0, 2))
    receipt.add_column("Key", style="dim")
    receipt.add_column("Value", style="bold")
    
    receipt.add_row("Order ID", f"#ORD-{int(time.time())}")
    receipt.add_row("Date", order_details['date'])
    receipt.add_row("Customer", order_details['user'])
    receipt.add_section()
    
    for item in order_details['items']:
        receipt.add_row(f"{item['qty']}x {item['name']}", f"₹{item['price']:,.2f}")
    
    receipt.add_section()
    receipt.add_row("Subtotal", f"₹{subtotal:,.2f}")
    receipt.add_row("GST (5%)", f"₹{tax:,.2f}")
    receipt.add_row("Platform Fee", f"₹{fees:,.2f}")
    receipt.add_row("[bold green]TOTAL PAID[/bold green]", f"[bold green]₹{order_details['total']:,.2f}[/bold green]")
    
    console.print(Panel(receipt, title="[bold yellow]THANK YOU FOR ORDERING![/bold yellow]", border_style="green", expand=False))

def user_menu(db):
    cart = []
    
    while True:
        console.clear()
        console.rule("[bold cyan]👤 USER MENU[/bold cyan]")
        
        print("1. View & Search Menu")
        print("2. View Cart")
        print("3. Checkout")
        print("4. Back to Main Menu")

        choice = Prompt.ask("\nChoose option", choices=["1", "2", "3", "4"])

        if choice == "1":
            # --- SEARCH & DISPLAY ---
            filter_txt = Prompt.ask("Search (Leave empty for all)", default="")
            
            table = Table(title="🍛 Biryani Menu", caption="[dim]*Prices include 5% GST. Flat ₹15 Platform Fee applies per order.[/dim]")
            table.add_column("ID", style="cyan")
            table.add_column("Name", style="bold")
            table.add_column("Type")
            table.add_column("Price (Incl. GST)", style="green")
            table.add_column("Popularity", style="magenta")

            found_recipes = []
            for r in db.get_recipes():
                if filter_txt.lower() in r['name'].lower() or filter_txt.lower() in r['type'].lower():
                    base_price = sum(i['cost'] for i in r['ingredients'])
                    incl_gst = base_price * 1.05
                    pop_badge = "⭐ Hot!" if r.get('popularity', 0) > 30 else ""
                    
                    table.add_row(str(r['id']), r['name'], r['type'], f"₹{incl_gst:,.2f}", pop_badge)
                    found_recipes.append(r)
            
            console.print(table)
            
            if not found_recipes:
                console.print("[red]No recipes found![/red]")
                Prompt.ask("Press Enter")
                continue

            # --- SELECT ID ---
            sel_id = IntPrompt.ask("Enter Recipe ID to view ingredients (0 to cancel)", default=0)
            
            if sel_id != 0:
                recipe = next((r for r in found_recipes if r['id'] == sel_id), None)
                
                if recipe:
                    # --- ASK SERVINGS ---
                    servings = IntPrompt.ask(f"How many servings of {recipe['name']}?", default=1)
                    
                    # --- SHOW INGREDIENTS TABLE ---
                    ing_table = Table(title=f"Ingredients for {servings} Servings")
                    ing_table.add_column("Ingredient")
                    ing_table.add_column("Quantity", style="magenta")
                    ing_table.add_column("Cost", style="green", justify="right")
                    
                    subtotal = 0
                    for ing in recipe['ingredients']:
                        final_qty = ing['qty'] * servings
                        final_cost = ing['cost'] * servings
                        ing_table.add_row(ing['item'], f"{final_qty:.2f}", f"₹{final_cost:.2f}")
                        subtotal += final_cost
                    
                    gst = subtotal * 0.05
                    total_incl_gst = subtotal + gst
                    
                    console.print(ing_table)
                    console.print(f"\nSubtotal: ₹{subtotal:,.2f}")
                    console.print(f"GST (5%): ₹{gst:,.2f}")
                    console.print(f"[bold green]Total (Incl. GST): ₹{total_incl_gst:,.2f}[/bold green]")
                    console.print("[dim]*Flat ₹15 Platform Fee added at checkout.[/dim]")

                    # --- SHOW NUTRIENTS ---
                    if recipe.get("nutrients"):
                        nut_table = Table(title="🥗 Nutritional Information")
                        nut_table.add_column("Nutrient", style="cyan")
                        nut_table.add_column("Value", style="magenta")

                        for key, value in recipe["nutrients"].items():
                            nut_table.add_row(str(key), str(value))

                        console.print(nut_table)
                    else:
                        console.print("[yellow]No nutritional data available.[/yellow]")
                    
                    if Confirm.ask("Add this to cart?"):
                        cart.append({"name": recipe['name'], "qty": servings, "price": subtotal})
                        console.print("[bold green]✔ Added to cart![/bold green]")
                        time.sleep(1)

        elif choice == "2":
            if not cart:
                console.print("[yellow]Cart is empty![/yellow]")
            else:
                table = Table(title="🛒 Your Cart", show_footer=True)
                table.add_column("Item")
                table.add_column("Servings", justify="center")
                table.add_column("Price", style="green", footer="[bold]Total Bill[/bold]")
                
                subtotal = 0
                for item in cart:
                    table.add_row(item['name'], str(item['qty']), f"₹{item['price']:.2f}")
                    subtotal += item['price']
                
                tax = subtotal * 0.05
                fees = 15.00 # Flat platform fee
                grand_total = subtotal + tax + fees
                
                table.columns[2].footer = f"[bold green]₹{grand_total:,.2f}[/bold green]"
                
                console.print(table)
                console.print(f"[dim]Subtotal: ₹{subtotal:,.2f} | GST (5%): ₹{tax:,.2f} | Platform Fee: ₹{fees:,.2f}[/dim]")
            Prompt.ask("Press Enter")

        elif choice == "3":
            if not cart:
                console.print("[red]Cart is empty![/red]")
                time.sleep(1)
                continue
            
            subtotal = sum(item['price'] for item in cart)
            tax = subtotal * 0.05
            fees = 15.00
            grand_total = subtotal + tax + fees
            
            console.print(f"\n[bold]Order Grand Total: ₹{grand_total:,.2f}[/bold]")
            if Confirm.ask("Proceed to Payment?"):
                payment_method = Prompt.ask("Select Payment Method", choices=["UPI", "Card", "Cash"])
                
                if payment_method != "Cash":
                    simulate_payment(grand_total, payment_method)
                else:
                    console.print("[yellow]Pay cash on delivery.[/yellow]")
                
                # Save Order
                order_details = {
                    "user": "Guest User",
                    "items": cart,
                    "total": grand_total,
                    "date": time.strftime("%Y-%m-%d %H:%M:%S")
                }
                db.add_order(order_details)
                
                # Show digital receipt
                show_receipt(order_details, subtotal, tax, fees)
                
                cart = [] 
                Prompt.ask("\nPress Enter to return to menu")

        elif choice == "4":
            break
