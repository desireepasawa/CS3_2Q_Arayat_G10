 
from raymundo import Playlist
from muneer_munnilakath import Song

playlist = Playlist()

while True:
    print("\n===== MUSIC PLAYLIST SYSTEM =====")
    print("1. Add a Song")
    print("2. Get a Song")
    print("3. Get All Songs")
    print("4. Remove a Song")
    print("5. Count Songs")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        title = input("Enter song title: ")
        artist = input("Enter artist: ")
        album = input("Enter album: ")
        duration = input("Enter duration: ")
        language = input("Enter language: ")

        song = Song(title, artist, album, duration, language)
        playlist.add(song)
        print("Song successfully added!")

    elif choice == "2":
        title = input("Enter song title: ")
        song = playlist.getBy(title)

        if song is not None:
            print(song)
            print("Album:", song.album)
            print("Duration:", song.duration)
            print("Language:", song.language)
        else:
            print("Song not found.")

    elif choice == "3":
        if playlist.count() > 0:
            for song in playlist.getAll():
                print(song)
        else:
            print("Your playlist is empty.")

    elif choice == "4":
        title = input("Enter song title to remove: ")

        if playlist.removeBy(title):
            print("Song successfully removed!")
        else:
            print("Song not found.")

    elif choice == "5":
        print("Total songs:", playlist.count())

    elif choice == "6":
        print("Thank you for using the Music Playlist System!")
        break

    else:
        print("Invalid choice. Please try again.")

