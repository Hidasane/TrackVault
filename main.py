class Track:

    def __init__(self, title, artist, genre, duration):
        self.title = title
        self.artist = artist
        self.genre = genre
        self.duration = duration

    def get_info(self):
        print("Title:",self.title)
        print("Artist:",self.artist)
        print("Genre:",self.genre)
        print("Duration:",self.duration)


tracks = []


def add_track():
    title = input("Enter title of the track: ")
    artist = input("Enter artist of the track: ")
    genre = input("Enter genre of the track: ")
    duration = input("Enter duration of the track: ")
    track = Track(title, artist, genre, duration)
    tracks.append(track)



def show_tracks():

    if tracks == []:
            print("No tracks found")
            return
    
    for track in tracks:
        track.get_info()
        print()


def find_track():

    if not tracks:
        print("No tracks found")
        return
    
    find = input("Enter title of the track to find: ")
    found = False
    for track in tracks:
        if find.lower() == track.title.lower():
            track.get_info()
            found = True
    if found == False:
         print("Track not found")
    


def remove_track():

    if not tracks:
        print("Tracks not found")
        return
    
    track_remove = input("Enter title of the track: ")
    found = False

    for track in tracks:
        if track_remove.lower() == track.title.lower():
            tracks.remove(track)
            print("Track removed")
            found = True
            break

    if found == False:
        print("Track not found")
    


def save_tracks():
    with open("tracks" + ".txt", "w", encoding="utf-8") as file:
        for track in tracks:
            file.write(track.title + "|" + track.artist + "|" + track.genre + "|" + track.duration + "\n")
    print("Tracks saved")


def load_tracks():
    try:
        with open("tracks.txt", "r", encoding="utf-8") as file:
            tracks.clear()

            for line in file:
                data = line.strip().split("|")
                track = Track(data[0], data[1], data[2], data[3])
                tracks.append(track)
        print("Tracks loaded")

    except FileNotFoundError:
        print("File not found")

load_tracks()

while True:
    try:

        print("=== TrackVault ===")
        print("1. Add track")
        print("2. Show tracks")
        print("3. Find track")
        print("4. Remove track")
        print("0. Exit")

        choice = int(input("Enter a number: "))
        if choice == 1:
            add_track()

        elif choice == 2:
            show_tracks()

        elif choice == 3:
            find_track()

        elif choice == 4:
            remove_track()

        elif choice == 0:
            save_tracks()
            print("Program Finished")
            break
        else:
            print("Try another number")

    except ValueError:
        print("Please enter a number")


