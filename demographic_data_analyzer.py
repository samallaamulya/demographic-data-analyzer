import pandas as pd

def calculate_demographics(file_path='data/demographic_data.csv'):
    # Load data
    df = pd.read_csv(file_path)

    # 1. How many people of each race?
    race_count = df['race'].value_counts()

    # 2. Average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. Percentage of people with Bachelors
    percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

    # 4. Percentage with advanced education earning >50K
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education_rich = round(((df[higher_education]['salary'] == '>50K').mean()) * 100, 1)

    # 5. Percentage without advanced education earning >50K
    lower_education = ~higher_education
    lower_education_rich = round(((df[lower_education]['salary'] == '>50K').mean()) * 100, 1)

    # 6. Minimum hours per week
    min_work_hours = df['hours-per-week'].min()

    # 7. Percentage of rich among those who work minimum hours
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage_min_workers = round(((num_min_workers['salary'] == '>50K').mean()) * 100, 1)

    # 8. Country with highest percentage of >50K earners
    country_counts = df.groupby('native-country')['salary'].value_counts(normalize=True).unstack()
    highest_earning_country = country_counts['>50K'].idxmax()
    highest_earning_country_percentage = round(country_counts['>50K'].max() * 100, 1)

    # 9. Most popular occupation for >50K earners in India
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_rich['occupation'].mode()[0]

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage_min_workers": rich_percentage_min_workers,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation
    }
