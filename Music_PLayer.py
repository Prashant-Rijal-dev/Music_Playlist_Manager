import random
from tabulate import tabulate
import os

# Helper function to clear the console for a cleaner UI
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class Song:
    """Represents a single song."""
    def __init__(self, title, artist, album, length):
        self.title = title
        self.artist = artist
        self.album = album
        self.length = length

    def __str__(self):
        # This is now mainly used for single-line outputs like "Now Playing"
        return f"{self.title} by {self.artist}"

    def to_list(self):
        # Helper to convert song object to a list for tabulate
        return [self.title, self.artist, self.album, self.length]

class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    # Appends a song to the end of the linked list
    def append(self, song):
        new_node = Node(song)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    # Displays the current playlist in a formatted table
    def display(self):
        print("\n" + "="*60)
        print("YOUR PLAYLIST".center(60))
        print("="*60)
        if not self.head:
            print("\nPlaylist is empty. Use option '3' to add songs.\n")
            return
        
        table_data = []
        current = self.head
        index = 1
        while current:
            table_data.append([index] + current.song.to_list())
            current = current.next
            index += 1
            
        headers = ["#", "Title", "Artist", "Album", "Length"]
        print(tabulate(table_data, headers=headers, tablefmt="grid"))

class Stack:
    def __init__(self):
        self.items = []

    # Pushes an item onto the top of the stack
    def push(self, item): self.items.append(item)
    # Removes and returns the item from the top of the stack
    def pop(self): return self.items.pop() if not self.is_empty() else None
    # Returns the item at the top of the stack without removing it
    def peek(self): return self.items[-1] if not self.is_empty() else None
    # Checks if the stack is empty
    def is_empty(self): return len(self.items) == 0

    # Displays the listening history (songs in the stack) in a formatted table
    def display(self):
        print("\n" + "="*60)
        print("LISTENING HISTORY".center(60))
        print("="*60)
        if self.is_empty():
            print("\nNo listening history found.\n")
        else:
            table_data = []
            # Display most recent first
            for song in reversed(self.items):
                table_data.append(song.to_list())
            headers = ["Title", "Artist", "Album", "Length"]
            print(tabulate(table_data, headers=headers, tablefmt="grid"))

class Queue:
    def __init__(self): self.items = []
    # Adds an item to the front of the queue
    def enqueue(self, item): self.items.insert(0, item)
    # Removes and returns the item from the back of the queue
    def dequeue(self): return self.items.pop() if not self.is_empty() else None
    # Checks if the queue is empty
    def is_empty(self): return len(self.items) == 0

class PriorityQueue:
    def __init__(self): self.items = []
    # Adds an item to the queue based on its priority
    def enqueue(self, item, priority):
        entry = (priority, item)
        if not self.items:
            self.items.append(entry)
            return
        for i, (p, _) in enumerate(self.items):
            if priority > p:
                self.items.insert(i, entry)
                return
        self.items.append(entry)
    # Removes and returns the item with the highest priority
    def dequeue(self): return self.items.pop(0)[1] if not self.is_empty() else None
    # Checks if the priority queue is empty
    def is_empty(self): return len(self.items) == 0

class MusicPlayer:
    def __init__(self):
        self.song_library = self.load_song_library()
        self.playlist = LinkedList()
        self.current_song_node = None
        self.history = Stack()
        self.play_next = Queue()
        self.party_queue = PriorityQueue()
        self.party_mode = False

    # Loads a predefined list of songs into the library
    def load_song_library(self):
        return [
            Song("Bohemian Rhapsody", "Queen", "A Night at the Opera", "5:55"),
            Song("Stairway to Heaven", "Led Zeppelin", "Led Zeppelin IV", "8:02"),
            Song("Hotel California", "Eagles", "Hotel California", "6:30"),
            Song("Smells Like Teen Spirit", "Nirvana", "Nevermind", "5:01"),
            Song("Imagine", "John Lennon", "Imagine", "3:01"),
            Song("One", "U2", "Achtung Baby", "4:36"),
            Song("Billie Jean", "Michael Jackson", "Thriller", "4:54"),
            Song("Like a Rolling Stone", "Bob Dylan", "Highway 61 Revisited", "6:13"),
            Song("Hey Jude", "The Beatles", "White Album", "7:11"),
            Song("Wonderwall", "Oasis", "What's the Story) Morning Glory?", "4:18")
        ]

    # Displays all songs available in the library
    def display_library(self):
        print("\n" + "="*60)
        print("SONG LIBRARY".center(60))
        print("="*60)
        table_data = []
        for i, song in enumerate(self.song_library, 1):
            table_data.append([i] + song.to_list())
        headers = ["#", "Title", "Artist", "Album", "Length"]
        print(tabulate(table_data, headers=headers, tablefmt="grid"))

    # Filters and displays songs by a user-specified artist
    def filter_songs_by_artist(self):
        artist = input("\nEnter artist name to filter by: ")
        
        found_songs = []
        for song in self.song_library:
            if artist.lower() in song.artist.lower():
                found_songs.append(song.to_list())
        
        print("\n" + "="*60)
        print(f"Songs by '{artist}'".center(60))
        print("="*60)

        if not found_songs:
            print(f"\nNo songs found for artist '{artist}'.\n")
        else:
            headers = ["Title", "Artist", "Album", "Length"]
            print(tabulate(found_songs, headers=headers, tablefmt="grid"))

    # Adds a selected song from the library to the current playlist
    def add_song_to_playlist(self):
        self.display_library()
        try:
            choice = int(input("\nEnter the number of the song to add: "))
            if 1 <= choice <= len(self.song_library):
                song = self.song_library[choice - 1]
                self.playlist.append(song)
                print(f"\nAdded '{song.title}' to the playlist.")
                if not self.current_song_node:
                    self.current_song_node = self.playlist.head
            else:
                print("\nInvalid choice. Please enter a number from the list.")
        except ValueError:
            print("\nInvalid input. Please enter a number.")

    # Shuffles the order of songs in the current playlist
    def shuffle_playlist(self):
        if not self.playlist.head:
            print("\nCannot shuffle an empty playlist.")
            return
            
        songs = []
        cur = self.playlist.head
        while cur:
            songs.append(cur.song)
            cur = cur.next
            
        random.shuffle(songs)
        
        self.playlist = LinkedList()
        for song in songs:
            self.playlist.append(song)
            
        self.current_song_node = self.playlist.head
        print("\nPlaylist has been shuffled.")
        self.playlist.display()

    # Plays the current song, or from 'Play Next' queue, or Party Queue
    def play_song(self):
        song_to_play = None
        source = "Playlist"

        if self.party_mode and not self.party_queue.is_empty():
            song_to_play = self.party_queue.dequeue()
            source = "Party Queue"
        elif not self.play_next.is_empty():
            song_to_play = self.play_next.dequeue()
            source = "'Play Next' Queue"
        elif self.current_song_node:
            song_to_play = self.current_song_node.song
        
        if song_to_play:
            print(f"\n▶️ Now Playing: '{song_to_play.title}' by {song_to_play.artist} (from {source})")
            self.history.push(song_to_play)
        else:
            print("\nNo songs available to play. Add songs to the playlist first.")

    # Advances to the next song in the playlist and plays it
    def next_song(self):
        if self.current_song_node and self.current_song_node.next:
            self.current_song_node = self.current_song_node.next
            self.play_song()
        else:
            print("\nReached the end of the playlist.")

    # gets the previous song
    def previous_song(self):
        if self.current_song_node and self.current_song_node.prev:
            self.current_song_node = self.current_song_node.prev
            self.play_song()
        else:
            print("\nAlready at the start of the playlist.")

    # adds song to play next
    def add_to_play_next(self):
        self.display_library()
        try:
            choice = int(input("\nEnter number of song to add to 'Play Next': "))
            if 1 <= choice <= len(self.song_library):
                song = self.song_library[choice - 1]
                self.play_next.enqueue(song)
                print(f"\nAdded '{song.title}' to the 'Play Next' queue.")
            else:
                print("\nInvalid choice.")
        except ValueError:
            print("\nInvalid input. Please enter a number.")

    #  upvote a song and add to list
    def party_mode_upvote(self):
        if not self.party_mode:
            print("\nParty Mode is OFF. Please toggle it on (Option 11) to upvote songs.")
            return
            
        self.display_library()
        try:
            song_choice = int(input("\nEnter number of the song to upvote: "))
            priority = int(input("Enter priority (e.g., 1-10, higher number plays sooner): "))
            
            if 1 <= song_choice <= len(self.song_library):
                song = self.song_library[song_choice - 1]
                self.party_queue.enqueue(song, priority)
                print(f"\nUpvoted '{song.title}' for Party Mode with priority {priority}!")
            else:
                print("\nInvalid song choice.")
        except ValueError:
            print("\nInvalid input. Please enter numbers.")

    # Party Mode on or off
    def toggle_party_mode(self):
        self.party_mode = not self.party_mode
        status = "ON" if self.party_mode else "OFF"
        print(f"\nParty Mode is now {status}.")
        if status == "ON":
            print("You can now upvote songs using option 12.")
            
    # user guide of the music player
    def display_user_guide(self):
        print("\n" + "="*60)
        print("USER GUIDE".center(60))
        print("="*60)
        guide_text = """
        Welcome to the Command-Line Music Player!

        Here’s a quick guide to get you started:

        STEP 1: CREATE YOUR PLAYLIST
        -----------------------------
        - You need songs in a playlist before you can play anything.
        - Use Option `1` to see all available songs in the Library.
        - Use Option `3` to add a song from the library to your playlist.
        - Add multiple songs to build your custom playlist!
        - Use Option `4` to view your playlist at any time.

        STEP 2: PLAY MUSIC
        ------------------
        - Use Option `6` to play the currently selected song.
        - Use Option `7` (Next) and Option `8` (Previous) to navigate.
        - To mix things up, use Option `5` to shuffle the entire playlist.

        ADVANCED FEATURES
        -----------------
        - Play Next (Option `9`): Want to hear a specific song immediately
          after the current one? Add it to the 'Play Next' queue.
        
        - Party Mode (Options `11` & `12`):
          1. First, turn on Party Mode with Option `11`.
          2. Now, users can 'upvote' songs using Option `12`.
          3. Upvoted songs are added to a special Party Queue and will
             play before the regular playlist, based on their priority!

        - History (Option `10`): See a list of all songs you've played.

        - Exit (Option `0`): Close the application.
        """
        print(guide_text)

    # Displays the main menu of the music player
    def display_main_menu(self):
        party_status = 'ON' if self.party_mode else 'OFF'
        menu_options = [
            [1, "Display Song Library"],
            [2, "Filter Songs by Artist"],
            [3, "Add Song to Playlist"],
            [4, "View Playlist"],
            [5, "Shuffle Playlist"],
            [6, "Play Current Song"],
            [7, "Next Song"],
            [8, "Previous Song"],
            [9, "Add to 'Play Next'"],
            [10, "View History"],
            [11, f"Toggle Party Mode (Currently: {party_status})"],
            [12, "Upvote a Song (Party Mode)"],
            [13, "Show User Guide"],
            [0, "Exit"]
        ]
        print("\n" + "="*50)
        print("MUSIC PLAYER MENU".center(50))
        print("="*50)
        print(tabulate(menu_options, headers=["Option", "Description"], tablefmt="grid"))
        choice = input("\nEnter your choice: ")
        return choice

    #  main loop of the music player application
    def run(self):
        while True:
            clear_screen()
            choice = self.display_main_menu()
            clear_screen()
            
            actions = {
                "1": self.display_library,
                "2": self.filter_songs_by_artist,
                "3": self.add_song_to_playlist,
                "4": self.playlist.display,
                "5": self.shuffle_playlist,
                "6": self.play_song,
                "7": self.next_song,
                "8": self.previous_song,
                "9": self.add_to_play_next,
                "10": self.history.display,
                "11": self.toggle_party_mode,
                "12": self.party_mode_upvote,
                "13": self.display_user_guide,
            }

            if choice == "0":
                print("Exiting Music Player. Goodbye!")
                break
            
            action = actions.get(choice)
            if action:
                action()
                input("\nPress Enter to return to the menu...")
            else:
                print("\nInvalid choice. Please try again.")
                input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    player = MusicPlayer()
    player.run()