import pandas as pd
import matplotlib.pyplot as plt

# Create movie database
movies_data = {
    'Title': [
        'The Shawshank Redemption', 'The Godfather', 'The Dark Knight',
        'The Godfather Part II', '12 Angry Men', 'Schindler\'s List',
        'Pulp Fiction', 'The Lord of the Rings: Return of the King',
        'The Good, the Bad and the Ugly', 'Fight Club', 'Inception',
        'Forrest Gump', 'The Matrix', 'Goodfellas', 'The Silence of the Lambs'
    ],
    'Year': [1994, 1972, 2008, 1974, 1957, 1993, 1994, 2003, 1966, 1999, 2010, 1994, 1999, 1990, 1991],
    'Rating': [9.3, 9.2, 9.0, 9.0, 9.0, 8.9, 8.9, 8.9, 8.8, 8.8, 8.8, 8.8, 8.7, 8.7, 8.6],
    'Genre': ['Drama', 'Crime', 'Action', 'Crime', 'Drama', 'Drama', 'Crime', 'Adventure', 'Western', 'Drama', 'Sci-Fi', 'Drama', 'Sci-Fi', 'Crime', 'Thriller']
}

df = pd.DataFrame(movies_data)

def show_menu():
    print("\n" + "="*50)
    print("🎬 MOVIE ANALYSIS SOFTWARE 🎬")
    print("="*50)
    print("1. View all movies")
    print("2. Search movie by title")
    print("3. Filter by genre")
    print("4. Show top rated movies")
    print("5. Show statistics")
    print("6. Show graphs")
    print("7. Exit")

def view_all():
    print("\n" + "="*60)
    print("ALL MOVIES IN DATABASE")
    print("="*60)
    for i, row in df.iterrows():
        print(f"{i+1}. {row['Title']} ({row['Year']}) - Rating: {row['Rating']} - Genre: {row['Genre']}")

def search_movie():
    search = input("\nEnter movie name: ").lower()
    result = df[df['Title'].str.lower().str.contains(search)]
    if len(result) > 0:
        print(f"\n✅ Found {len(result)} movie(s):")
        for i, row in result.iterrows():
            print(f"   🎬 {row['Title']} ({row['Year']}) - Rating: {row['Rating']}")
    else:
        print("❌ No movie found")

def filter_genre():
    print(f"\nAvailable Genres: {df['Genre'].unique().tolist()}")
    genre = input("Enter genre: ").capitalize()
    result = df[df['Genre'].str.lower() == genre.lower()]
    if len(result) > 0:
        print(f"\n✅ {len(result)} movie(s) in {genre}:")
        for i, row in result.iterrows():
            print(f"   🎬 {row['Title']} ({row['Year']}) - Rating: {row['Rating']}")
    else:
        print(f"❌ No movies found in {genre}")

def top_rated():
    n = int(input("\nHow many top movies? "))
    top = df.nlargest(n, 'Rating')[['Title', 'Year', 'Rating', 'Genre']]
    print(f"\n🏆 TOP {n} RATED MOVIES:")
    for i, row in top.iterrows():
        print(f"{i+1}. {row['Title']} ({row['Year']}) - {row['Rating']} ⭐ - {row['Genre']}")

def show_stats():
    print("\n" + "="*50)
    print("MOVIE DATABASE STATISTICS")
    print("="*50)
    print(f"📊 Total movies: {len(df)}")
    print(f"⭐ Average rating: {df['Rating'].mean():.2f}")
    print(f"🏆 Highest rating: {df['Rating'].max()}")
    print(f"📉 Lowest rating: {df['Rating'].min()}")
    print(f"📅 Oldest movie: {df['Year'].min()}")
    print(f"📅 Newest movie: {df['Year'].max()}")
    print(f"\n🎭 Genres: {', '.join(df['Genre'].unique())}")

def show_graphs():
    plt.figure(figsize=(10,4))
    plt.subplot(1,2,1)
    plt.hist(df['Rating'], bins=10, edgecolor='black', color='skyblue')
    plt.title('Rating Distribution')
    plt.xlabel('Rating')
    plt.ylabel('Number of Movies')
    
    plt.subplot(1,2,2)
    top10 = df.nlargest(10, 'Rating')
    plt.barh(top10['Title'], top10['Rating'], color='lightcoral')
    plt.title('Top 10 Movies')
    plt.xlabel('Rating')
    plt.tight_layout()
    plt.show()

def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-7): ")
        
        if choice == '1':
            view_all()
        elif choice == '2':
            search_movie()
        elif choice == '3':
            filter_genre()
        elif choice == '4':
            top_rated()
        elif choice == '5':
            show_stats()
        elif choice == '6':
            show_graphs()
        elif choice == '7':
            print("\n👋 Goodbye! Thanks for using Movie Software!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()