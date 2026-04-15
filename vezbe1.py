import json
import csv

def parse_duration(duration_str):
    h, m = map(int, duration_str.split(':'))
    return h * 60 + m

def format_duration(minutes):
    return f"{minutes // 60}h{minutes % 60}min"

def load_movies():
    movies = []
    try:
        with open('filmovi.txt', 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split('/')
                if len(parts) < 9: continue
                movie = {
                    "id": int(parts[0]),
                    "naziv": parts[1],
                    "zanr": parts[2].split('_'),
                    "trajanje": parts[3],
                    "glumci": parts[4].split('_'),
                    "godina": int(parts[5]),
                    "status": parts[6],
                    "ocena": int(parts[7]) if parts[7] != 'None' else None,
                    "jezik": parts[8].split('_')
                }
                movies.append(movie)
    except FileNotFoundError:
        pass
    return movies

def save_movies(movies):
    with open('filmovi.txt', 'w', encoding='utf-8') as f:
        for m in movies:
            line = f"{m['id']}/{m['naziv']}/{'_'.join(m['zanr'])}/{m['trajanje']}/{'_'.join(m['glumci'])}/{m['godina']}/{m['status']}/{m['ocena'] if m['ocena'] else 'None'}/{'_'.join(m['jezik'])}\n"
            f.write(line)

def add_movie(movies, naziv, zanrovi, trajanje, glumci, godina, status, jezici):
    new_id = max([m['id'] for m in movies], default=0) + 1
    movie = {
        "id": new_id, "naziv": naziv, "zanr": zanrovi, "trajanje": trajanje,
        "glumci": glumci, "godina": godina, "status": status, "ocena": None, "jezik": jezici
    }
    movies.append(movie)
    save_movies(movies)

def delete_movie(movies, rbr):
    movies[:] = [m for m in movies if m['id'] != rbr]
    save_movies(movies)

def print_all(movies):
    for m in movies:
        print(f"{m['naziv']} ({m['godina']})")

def find_in_range(movies, start, end):
    return [m for m in movies if start <= m['godina'] <= end]

def avg_duration(movies):
    if not movies: return 0
    total = sum(parse_duration(m['trajanje']) for m in movies)
    return total / len(movies)

def avg_duration_genre(movies, target_genre):
    filtered = [m for m in movies if target_genre in m['zanr']]
    return avg_duration(filtered)

def rate_movie(movies, movie_id, rating):
    for m in movies:
        if m['id'] == movie_id:
            if m['status'] in ['ODGLEDANO', 'ODUSTAJANJE']:
                m['ocena'] = rating
                save_movies(movies)
                return True
    return False

def save_to_json(movies):
    with open('filmovi_json.txt', 'w') as f:
        json.dump(movies, f)

def save_to_csv(movies):
    if not movies: return
    keys = movies[0].keys()
    with open('filmovi.csv', 'w', newline='', encoding='utf-8') as f:
        dict_writer = csv.DictWriter(f, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(movies)

if __name__ == '__main__':
    movies_list = load_movies()
    add_movie(movies_list, "Inception", ["Sci-Fi", "Action"], "02:28", ["Leonardo DiCaprio"], 2010, "PLANIRANO", ["English"])