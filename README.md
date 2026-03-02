# Boost Wish Calculator

A lightweight graphical tool designed to help you optimize your Mudae `$boostwish` investments. Calculate the exact number of rolls you should invest into the `$boostwish` command to maximize your chances of pulling a wished character.

## Features
- Clean and simple Tkinter interface
- Fill in stats directly as they appear from the Mudae `$bonus` and `$wl` commands
- Instantly view the expected yield (Score) for every possible boost investment
- Highlights your optimal strategy to maximize wish chances

## Prerequisites

- [Python 3.x](https://www.python.org/downloads/) installed.
- (Optional) `tkinter` is usually included with Python, but some Linux distributions may require you to install it separately.

## How to Run

1. Clone or download this repository.
2. Double-click the `launch.bat` file to open the calculator.
3. Fill in the values by referencing your output from Mudae (`$bonus` and `$wl`).
4. Click **Calculate Optimal Boost**.

## Getting Your Parameters

The calculator takes the exact values as shown in your Mudae `$bonus` output, eliminating the need for mental math:
- **Rolls per hour**: Copy the `+X` value from the line starting with `:addroll: · Rolls per hour:`
- **Wishlist slots**: Copy the `+X` value from the line starting with `:wlslot: · Wishlist slots:`
- **Starwish slots**: Copy the `+X` value from the line starting with `:sw: · Starwish slots:`
- **Spawn bonus for wishes**: Copy the `+X%` value
- **Additional % spawn bonus for $starwish**: Copy the `+X%` value
- **Additional Wishlist Bonuses (Ourosphere)**: Check your `$wl` output and add up any Ourosphere wishlist bonuses you have.

## How the Scoring Works

The calculator ranks options using an **Expected Yield (Score)** approach:
`Score = (Effective Rolls) × (Final Wish Multiplier)`

1. **Effective Rolls**: Calculated as `Total Rolls - Rolls Invested into Boost`.
2. **Base Multiplier**: Consists of your standard base `1.0` plus your standard Wishlist Spawn Bonus and your average Ourosphere bonus per character.
3. **Boost Bonus**: Dependent on the amount invested, using Mudae's piecewise scaling logic for `$boostwish` (e.g. `+20%` per roll up to 5, `+15%` up to 15, etc.).
4. **Final Wish Multiplier**: `Base Multiplier + Boost Bonus`

The application builds a table calculating the expected value for every possible investment amount and highlights the optimal state where your (Rolls left) × (Wish chances) is highest.
