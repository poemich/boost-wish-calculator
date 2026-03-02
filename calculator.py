def calculate_optimal_boost(config_data):
    # --- 1. Calculate Effective Base Multipliers ---
    
    # Calculate the average bonus per character from Ourospheres
    wished_chars = config_data.get('wished_characters', 0)
    ourosphere_bonuses = config_data.get('additional_wishlist_bonuses', 0)
    
    if wished_chars > 0:
        ourosphere_per_char = ourosphere_bonuses / wished_chars
    else:
        ourosphere_per_char = 0

    # Base Multiplier for a Regular Wish
    base_wish_mult = 1.0 + config_data.get('additional_wished_characters_bonus', 0) + ourosphere_per_char
    
    # Base Multiplier for a Star Wish
    base_star_mult = base_wish_mult + config_data.get('additional_star_wished_characters_bonus', 0)

    # Total available rolls to start with
    total_rolls = config_data.get('BASE_ROLLS_PER_HOUR', 0) + config_data.get('additional_rolls_per_hour', 0)
    
    best_k = -1
    highest_score = -1
    
    output_rows = []

    add_rolls = config_data.get('additional_rolls_per_hour', 0)
    # --- 2. Optimization Loop ---
    for k in range(add_rolls + 1):
        
        # Remaining rolls after investment
        current_rolls = total_rolls - k
        
        # Calculate Boost Bonus
        boost_bonus = 0
        if k <= 5:
            boost_bonus = k * 0.20
        elif k <= 15:
            boost_bonus = 1.0 + (k - 5) * 0.15
        elif k <= 100:
            boost_bonus = 2.5 + (k - 15) * 0.10
        else:
            boost_bonus = 11.0 + (k - 100) * 0.05
            
        # Final Wish Multiplier = Base + Boost
        final_wish_mult = base_wish_mult + boost_bonus
        
        # The Score: Rolls * Multiplier
        score = current_rolls * final_wish_mult
        
        if score > highest_score:
            highest_score = score
            best_k = k
            
        # Store all rows so we can format the best one with >>
        output_rows.append((k, current_rolls, final_wish_mult, score))
        
    return {
        "summary": {
            "total_rolls": total_rolls,
            "ourosphere_per_char": ourosphere_per_char,
            "base_wish_mult": base_wish_mult,
            "base_star_mult": base_star_mult
        },
        "rows": output_rows,
        "best_k": best_k,
        "highest_score": highest_score
    }
