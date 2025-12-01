import sqlite3
import random
import matplotlib.pyplot as plt

# -----------------------------
# Function 1: Create database & table
# -----------------------------
def create_database():
    db_name = "population_MP.db"
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS population (
            city TEXT,
            year INTEGER,
            population INTEGER
        )
    """)

    conn.commit()
    conn.close()
    print("Database and table created successfully!")

# -----------------------------
# Function 2: Insert 10 cities + simulate 20 years
# -----------------------------
def insert_data_and_simulate():
    db_name = "population_MP.db"
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # 10 Florida cities with estimated 2023 populations
    cities = {
        "Miami": 449514,
        "Orlando": 316081,
        "Tampa": 403364,
        "Jacksonville": 971319,
        "Tallahassee": 204345,
        "St. Petersburg": 261256,
        "Fort Lauderdale": 183445,
        "Hialeah": 220490,
        "Sarasota": 58386,
        "Gainesville": 145230
    }

    # Insert 2023 data
    for city, pop in cities.items():
        cursor.execute("INSERT INTO population VALUES (?, ?, ?)", (city, 2023, pop))

    # Simulate growth or decline for each city for 20 years
    for city, pop in cities.items():
        current_pop = pop

        for year in range(2024, 2044):
            rate = random.uniform(-0.03, 0.05)  # -3% decline to +5% growth
            current_pop = int(current_pop * (1 + rate))

            cursor.execute("INSERT INTO population VALUES (?, ?, ?)", (city, year, current_pop))

    conn.commit()
    conn.close()
    print("Data inserted and population simulation completed!")

# -----------------------------
# Function 3: Visualize population growth for chosen city
# -----------------------------
def show_population_growth():
    db_name = "population_MP.db"
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # List of valid cities for user
    cities = [
        "Miami", "Orlando", "Tampa", "Jacksonville", "Tallahassee",
        "St. Petersburg", "Fort Lauderdale", "Hialeah", "Sarasota", "Gainesville"
    ]

    print("\nAvailable cities:")
    for c in cities:
        print(" -", c)

    city = input("\nEnter a city name exactly as shown: ")

    if city not in cities:
        print("Invalid city. Try again.")
        return

    cursor.execute("SELECT year, population FROM population WHERE city = ? ORDER BY year", (city,))
    rows = cursor.fetchall()

    years = [r[0] for r in rows]
    populations = [r[1] for r in rows]

    conn.close()

    # Plot
    plt.figure(figsize=(8,5))
    plt.plot(years, populations, marker="o")
    plt.title(f"Population Growth: {city}")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.grid(True)
    plt.show()

# -----------------------------
# MAIN PROGRAM
# -----------------------------
def main():
    create_database()
    insert_data_and_simulate()
    show_population_growth()

if __name__ == "__main__":
    main()
