import requests
import pandas as pd

API_KEY = "d70bfcac628547786d990499ae04e80d"  # your TMDB API key

# --- Functions ---
def check_internet():
    try:
        r = requests.get("https://api.themoviedb.org/3/movie/popular")
        return True
    except:
        return False

def fetch_popular():
    url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&language=en-US&page=1"
    r = requests.get(url)
    if r.status_code == 200:
        return r.json()['results']
    else:
        print("Error fetching popular movies:", r.status_code)
        return []

def search_movie(title):
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={title}"
    r = requests.get(url)
    if r.status_code == 200:
        return r.json()['results']
    else:
        print("Error searching movie:", r.status_code)
        return []

def recommend_by_genre(genre_id):
    url = f"https://api.themoviedb.org/3/discover/movie?api_key={API_KEY}&with_genres={genre_id}&sort_by=vote_average.desc"
    r = requests.get(url)
    if r.status_code == 200:
        return r.json()['results']
    else:
        print("Error fetching recommendations:", r.status_code)
        return []

def get_genres():
    url = f"https://api.themoviedb.org/3/genre/movie/list?api_key={API_KEY}&language=en-US"
    r = requests.get(url)
    if r.status_code == 200:
        return {g['name']: g['id'] for g in r.json()['genres']}
    else:
        return {}

def display_movies(movies):
    if not movies:
        print("No movies found!")
        return
    df = pd.DataFrame([[m['title'], m.get('release_date',''), m.get('vote_average','')] for m in movies],
                      columns=['Title','Release Date','Rating'])
    print(df.head(10))

# --- Main Program ---
if not check_internet():
    print("Internet connection required. Please connect to the internet.")
    exit()

genres = get_genres()

while True:
    print("\n1. See Popular Movies\n2. Search Movie by Title\n3. Recommend by Genre\n4. Exit")
    choice = input("Choose option: ")
    
    if choice == '1':
        popular = fetch_popular()
        print("\nPopular Movies:")
        display_movies(popular)
    
    elif choice == '2':
        title = input("Enter movie title: ")
        results = search_movie(title)
        print(f"\nSearch Results for '{title}':")
        display_movies(results)
    
    elif choice == '3':
        print("\nAvailable Genres:", ', '.join(genres.keys()))
        g = input("Choose genre: ")
        gid = genres.get(g.title())
        if gid:
            recs = recommend_by_genre(gid)
            print(f"\nTop {g.title()} Movies:")
            display_movies(recs)
        else:
            print("Invalid genre!")
    
    elif choice == '4':
        print("Exiting.")
        break
    
    else:
        print("Invalid option, try again.")
