import tkinter as tk
from tkinter import ttk, messagebox
from calculator import calculate_optimal_boost

class BoostWishCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Boost Wish Calculator")
        self.root.geometry("600x700")
        self.root.configure(padx=20, pady=20)
        
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Title
        title_label = ttk.Label(self.root, text="Boost Wish Calculator", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Input Frame
        input_frame = ttk.LabelFrame(self.root, text="Configuration parameters (From Mudae)", padding=(15, 15))
        input_frame.pack(fill="x", pady=(0, 20))
        
        # Dictionary to hold string variables for inputs
        self.vars = {}
        
        # Updated fields to match User's direct $bonus output
        fields = [
            ("Base Rolls Per Hour", "base_rolls", "10"),
            ("Rolls per hour (+X) [$bonus]", "add_rolls", "20"),
            ("Wishlist slots (+X) [$bonus]", "add_wl_slots", "16"),
            ("Starwish slots (+X) [$bonus]", "add_sw_slots", "2"),
            ("Spawn bonus for wishes (+X%) [$bonus]", "spawn_bonus_wl", "325"),
            ("Additional % spawn bonus for $starwish (+X%) [$bonus]", "spawn_bonus_sw", "275"),
            ("Additional Ourosphere Wish Bonuses (+X%) [from $wl]", "ourosphere", "675")
        ]
        
        for i, (label_text, key, default_val) in enumerate(fields):
            lbl = ttk.Label(input_frame, text=label_text)
            lbl.grid(row=i, column=0, sticky="w", pady=5, padx=(0, 10))
            
            var = tk.StringVar(value=default_val)
            self.vars[key] = var
            
            entry = ttk.Entry(input_frame, textvariable=var, width=15)
            entry.grid(row=i, column=1, sticky="e", pady=5)
            
        # Calculate Button
        calc_btn = ttk.Button(self.root, text="Calculate Optimal Boost", command=self.calculate)
        calc_btn.pack(pady=(0, 20))
        
        # Output Area
        output_frame = ttk.LabelFrame(self.root, text="Results", padding=(10, 10))
        output_frame.pack(fill="both", expand=True)

        # Summary Labels
        self.summary_var = tk.StringVar(value="")
        summary_label = ttk.Label(output_frame, textvariable=self.summary_var, justify="left", font=("Segoe UI", 9))
        summary_label.pack(anchor="w", pady=(0, 10))
        
        self.optimal_var = tk.StringVar(value="Optimal Strategy: -")
        optimal_label = ttk.Label(output_frame, textvariable=self.optimal_var, font=("Segoe UI", 10, "bold"), foreground="#2e7d32")
        optimal_label.pack(anchor="w", pady=(0, 10))

        # Treeview for the results table
        columns = ("k", "rolls", "wish_mult", "score")
        self.tree = ttk.Treeview(output_frame, columns=columns, show="headings", height=10)
        self.tree.heading("k", text="Invest")
        self.tree.heading("rolls", text="Rolls")
        self.tree.heading("wish_mult", text="Wish Mult")
        self.tree.heading("score", text="Score (Exp. Yield)")

        self.tree.column("k", width=60, anchor="center")
        self.tree.column("rolls", width=60, anchor="center")
        self.tree.column("wish_mult", width=100, anchor="center")
        self.tree.column("score", width=150, anchor="center")

        # Add scrollbar to Treeview
        scrollbar = ttk.Scrollbar(output_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
    def calculate(self):
        try:
            # Parse inputs
            base_rolls = int(self.vars["base_rolls"].get())
            add_rolls = int(self.vars["add_rolls"].get())
            add_wl_slots = int(self.vars["add_wl_slots"].get())
            add_sw_slots = int(self.vars["add_sw_slots"].get())
            
            # Percentages should be divided by 100 for the multiplier math
            spawn_bonus_wl = float(self.vars["spawn_bonus_wl"].get()) / 100.0
            spawn_bonus_sw = float(self.vars["spawn_bonus_sw"].get()) / 100.0
            ourosphere = float(self.vars["ourosphere"].get()) / 100.0
            
            # Build config_data to match what calculator expects
            config_data = {
                "BASE_ROLLS_PER_HOUR": base_rolls,
                "additional_rolls_per_hour": add_rolls,
                "wished_characters": 5 + add_wl_slots,          # Base 5
                "star_wished_characters": 1 + add_sw_slots,     # Base 1
                "additional_wished_characters_bonus": spawn_bonus_wl,
                "additional_star_wished_characters_bonus": spawn_bonus_sw,
                "additional_wishlist_bonuses": ourosphere
            }
            
            result_data = calculate_optimal_boost(config_data)
            
            # Clear previous results
            for item in self.tree.get_children():
                self.tree.delete(item)
                
            # Populate summary
            s = result_data["summary"]
            summary_text = (
                f"Total Rolls: {s['total_rolls']} | "
                f"Ourosphere/Char: +{s['ourosphere_per_char']:.2%} | "
                f"Base Wish Mult: {s['base_wish_mult']:.4f}x | "
                f"Base Star Mult: {s['base_star_mult']:.4f}x"
            )
            self.summary_var.set(summary_text)
            
            best_k = result_data["best_k"]
            highest_score = result_data["highest_score"]
            self.optimal_var.set(f"OPTIMAL STRATEGY: Invest {best_k} rolls (Score: {highest_score:.4f})")

            # Insert rows
            for row in result_data["rows"]:
                k, current_rolls, final_wish_mult, score = row
                
                # Format numbers
                values = (k, current_rolls, f"{final_wish_mult:.4f}x", f"{score:.4f}")
                
                # Insert item
                item_id = self.tree.insert("", "end", values=values)
                
                # Highlight the best row
                if k == best_k:
                    self.tree.item(item_id, tags=('best',))
            
            # Configure tag color
            self.tree.tag_configure('best', background='#e8f5e9', foreground='#2e7d32', font=("Segoe UI", 9, "bold"))
            
            # Auto-scroll to best k if it's off screen
            # Find index of best_k (which is just best_k since list starts at 0)
            best_item = self.tree.get_children()[best_k]
            self.tree.see(best_item)

        except ValueError:
            messagebox.showerror("Invalid Input", "Please ensure all inputs are valid numbers.")

if __name__ == "__main__":
    root = tk.Tk()
    app = BoostWishCalculatorApp(root)
    root.mainloop()