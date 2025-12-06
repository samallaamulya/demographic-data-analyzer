from demographic_data_analyzer import calculate_demographics

if __name__ == "__main__":
    results = calculate_demographics()
    for key, value in results.items():
        print(f"{key}: {value}")
