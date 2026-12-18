"""
Hangman - desktop edition.

The game functions are the original console code (load_words, choose_word,
is_word_guessed, get_guessed_word, get_available_letters, hangman,
match_with_gaps, show_possible_matches, hangman_with_hints).
Lines marked "# NEW" and everything after the "NEW" banner were added to make
it a windowed program with log in / sign up, statistics and a leaderboard.

Run:            py hangman.py
Console mode:   py hangman.py --console   (the original text game)
"""

import random
import string
import os                                                                                  
import sys                                                                                 

WORDLIST_FILENAME = "words.txt"

# used when words.txt cannot be found, so the program still opens
BUILTIN_WORDS = """
apple banana orange grape lemon cherry peach melon garden flower forest river
mountain ocean island desert valley castle bridge tower window kitchen pillow
blanket mirror candle pencil eraser notebook school teacher student doctor pilot
engineer farmer painter music guitar piano violin drum rocket planet galaxy comet
dragon knight wizard pirate treasure jungle tiger monkey rabbit turtle dolphin
penguin giraffe elephant butterfly spider eagle parrot camel squirrel hedgehog
bicycle airplane train subway helmet jacket glove sweater pocket wallet umbrella
compass puzzle balloon picnic holiday camera letter stamp newspaper library
museum theater cinema stadium market bakery coffee sugar butter cheese bread
cookie pumpkin carrot potato tomato onion pepper thunder rainbow storm winter
summer autumn spring morning evening shadow silver golden marble crystal diamond
volcano glacier harbor lantern journey adventure mystery science history language
keyboard monitor printer battery magnet telescope microscope chemistry physics
""".split()
WORD_SOURCE = WORDLIST_FILENAME          # shown in the menu


def app_dir():                           
    """Folder that holds the exe (or this .py file)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def load_words():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    global WORD_SOURCE                   # NEW
    print("Loading word list from file...")
    path = os.path.join(app_dir(), WORDLIST_FILENAME)      #  look next to the program, not the current folder
    try:                                                   #  don't crash if words.txt is missing
                                                                                           # inFile: file
        inFile = open(path, 'r')
                                                                                           # line: string
        line = inFile.read()                               #  read() so one-word-per-line files work too
        inFile.close()
                                                                                           # wordlist: list of strings
        wordlist = [w.lower() for w in line.split() if w.isascii() and w.isalpha()]
    except OSError:
        wordlist = []
    if not wordlist:                                       # fall back to the built-in list
        wordlist = BUILTIN_WORDS
        WORD_SOURCE = "built-in list"
    print("  ", len(wordlist), "words loaded.")
    return wordlist



def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)
    
    Returns a word from wordlist at random
    """
    return random.choice(wordlist)


                                                                                           # Load the list of words into the variable wordlist
                                                                                           # so that it can be accessed from anywhere in the program
wordlist = load_words()


def is_word_guessed(secret_word, letters_guessed):
    '''
    secret_word: string, the word the user is guessing; assumes all letters are
      lowercase
    letters_guessed: list (of letters), which letters have been guessed so far;
      assumes that all letters are lowercase
    returns: boolean, True if all the letters of secret_word are in letters_guessed;
      False otherwise
    '''
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True



def get_guessed_word(secret_word, letters_guessed):
    '''
    secret_word: string, the word the user is guessing
    letters_guessed: list (of letters), which letters have been guessed so far
    returns: string, comprised of letters, underscores (_), and spaces that represents
      which letters in secret_word have been guessed so far.
    '''
    result = ''
    for letter in secret_word:
        if letter in letters_guessed:
           result += letter
        else:
            result += '_ '
    return result



def get_available_letters(letters_guessed):
    '''
    letters_guessed: list (of letters), which letters have been guessed so far
    returns: string (of letters), comprised of letters that represents which letters have not
      yet been guessed.
    '''
    result= ''
    for letter in string.ascii_lowercase:
        if letter not in letters_guessed:
            result += letter
    return result
    
    

def hangman(secret_word):
    '''
    secret_word: string, the secret word to guess.
    
    Starts up an interactive game of Hangman.
    
    * At the start of the game, let the user know how many 
      letters the secret_word contains and how many guesses s/he starts with.
      
    * The user should start with 6 guesses

    * Before each round, you should display to the user how many guesses
      s/he has left and the letters that the user has not yet guessed.
    
    * Ask the user to supply one guess per round. Remember to make
      sure that the user puts in a letter!
    
    * The user should receive feedback immediately after each guess 
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the 
      partially guessed word so far.
    
    Follows the other limitations detailed in the problem write-up.
    '''
    guesses_remaining = 6
    warnings_remaining = 3
    letters_guessed = []

    print('Welcome to the game Hangman!')
    print('I am thinking of a word that is', len(secret_word), 'letters long.')
    print('You have', warnings_remaining, 'warnings left.')
    print('-------------')

    while guesses_remaining > 0 and not is_word_guessed(secret_word, letters_guessed):
        print('You have', guesses_remaining, 'guesses left.')
        print('Available letters:', get_available_letters(letters_guessed))
        guess = input('Please guess a letter: ').lower()

        if not guess.isalpha() or len(guess) != 1:                 # CASE 1: input is not a letter
            if warnings_remaining > 0:                             #   if the user still has warnings
                warnings_remaining -= 1                            #   lose one warning
                print('Oops! That is not a valid letter. You have', warnings_remaining, 'warnings left:', get_guessed_word(secret_word, letters_guessed))
            else:                                                  #   if no warnings are left
                guesses_remaining -= 1                             #   lose one guess
                print('Oops! That is not a valid letter. You have no warnings left so you lose one guess:', get_guessed_word(secret_word, letters_guessed))

        elif guess in letters_guessed:                             # CASE 2: letter was already guessed
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print("Oops! You've already guessed that letter. You have", warnings_remaining, 'warnings left:', get_guessed_word(secret_word, letters_guessed))
            else:
                guesses_remaining -= 1
                print("Oops! You've already guessed that letter. You have no warnings left so you lose one guess:", get_guessed_word(secret_word, letters_guessed))

        else:                                                      # CASE 3: a new valid letter
            letters_guessed.append(guess)                          #   add it to the guessed letters
            if guess in secret_word:                               #   if the letter is in the word
                print('Good guess:', get_guessed_word(secret_word, letters_guessed))
            else:                                                  #   if the letter is not in the word
                if guess in 'aeiou':                               #   vowel: lose two guesses
                    guesses_remaining -= 2
                else:                                              #   consonant: lose one guess
                    guesses_remaining -= 1
                print('Oops! That letter is not in my word:', get_guessed_word(secret_word, letters_guessed))
        print('------------')

    if is_word_guessed(secret_word, letters_guessed):              # the user found the word
        print('Congratulations, you won!')
        score = guesses_remaining * len(set(secret_word))          # score = guesses left * unique letters
        print('Your total score for this game is:', score)
    else:                                                          # the user ran out of guesses
        print('Sorry, you ran out of guesses. The word was', secret_word)
   


def match_with_gaps(my_word, other_word):
    '''
    my_word: string with _ characters, current guess of secret word
    other_word: string, regular English word
    returns: boolean, True if all the actual letters of my_word match the 
        corresponding letters of other_word, or the letter is the special symbol
        _ , and my_word and other_word are of the same length;
        False otherwise: 
    '''
    my_word = my_word.replace(' ', '')                             # remove spaces: "a_ _ le" -> "a__le"

    if len(my_word) != len(other_word):                            # if the lengths are different
        return False                                               # they cannot be the same word

    for i in range(len(my_word)):                                  # check each position one by one (i = index)
        if my_word[i] != '_':                                      # if there is a LETTER in my_word and it is not the same as in other_word
            if my_word[i] != other_word[i]:
                return False                                       # it does not match
        else:                                                      # if there is a _ in my_word
            if other_word[i] in my_word:                           # and that letter is already revealed in my_word
                return False                                       # it does not match

    return True                                                    # no mismatch found in any position



def show_possible_matches(my_word):
    '''
    my_word: string with _ characters, current guess of secret word
    returns: nothing, but should print out every word in wordlist that matches my_word
             Keep in mind that in hangman when a letter is guessed, all the positions
             at which that letter occurs in the secret word are revealed.
             Therefore, the hidden letter(_ ) cannot be one of the letters in the word
             that has already been revealed.

    '''
    result = ''                                                     # start with an empty string
    for word in wordlist:                                           # check every word in the word list
        if match_with_gaps(my_word, word):                          # if the word matches my_word
            result += word + ' '                                    # add it to the result with a space
    if result == '':                                                # if no word was added
        print('No matches found')
    else:
        print(result)



def get_possible_matches(my_word):                                  
    '''
    Same as show_possible_matches, but returns the words as a list so the
    window can show them.
    my_word: string with _ characters, current guess of secret word
    '''
    return [word for word in wordlist if match_with_gaps(my_word, word)]



def hangman_with_hints(secret_word):
    '''
    secret_word: string, the secret word to guess.
    
    Starts up an interactive game of Hangman.
    
    * At the start of the game, let the user know how many 
      letters the secret_word contains and how many guesses s/he starts with.
      
    * The user should start with 6 guesses
    
    * Before each round, you should display to the user how many guesses
      s/he has left and the letters that the user has not yet guessed.
    
    * Ask the user to supply one guess per round. Make sure to check that the user guesses a letter
      
    * The user should receive feedback immediately after each guess 
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the 
      partially guessed word so far.
      
    * If the guess is the symbol *, print out all words in wordlist that
      matches the current guessed word. 
    
    Follows the other limitations detailed in the problem write-up.
    '''
    guesses_remaining = 6
    warnings_remaining = 3
    letters_guessed = []

    print('Welcome to the game Hangman!')
    print('I am thinking of a word that is', len(secret_word), 'letters long.')
    print('You have', warnings_remaining, 'warnings left.')
    print('-------------')

    while guesses_remaining > 0 and not is_word_guessed(secret_word, letters_guessed):
        print('You have', guesses_remaining, 'guesses left.')
        print('Available letters:', get_available_letters(letters_guessed))
        guess = input('Please guess a letter: ').lower()

        if guess == '*':                                           # CASE: the user asks for a hint
            print('Possible word matches are:')
            show_possible_matches(get_guessed_word(secret_word, letters_guessed))

        elif not guess.isalpha() or len(guess) != 1:               # CASE 1: input is not a letter
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print('Oops! That is not a valid letter. You have', warnings_remaining, 'warnings left:', get_guessed_word(secret_word, letters_guessed))
            else:
                guesses_remaining -= 1
                print('Oops! That is not a valid letter. You have no warnings left so you lose one guess:', get_guessed_word(secret_word, letters_guessed))

        elif guess in letters_guessed:                             # CASE 2: letter was already guessed
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print("Oops! You've already guessed that letter. You have", warnings_remaining, 'warnings left:', get_guessed_word(secret_word, letters_guessed))
            else:
                guesses_remaining -= 1
                print("Oops! You've already guessed that letter. You have no warnings left so you lose one guess:", get_guessed_word(secret_word, letters_guessed))

        else:                                                      # CASE 3: a new valid letter
            letters_guessed.append(guess)
            if guess in secret_word:
                print('Good guess:', get_guessed_word(secret_word, letters_guessed))
            else:
                if guess in 'aeiou':                               # vowel: lose two guesses
                    guesses_remaining -= 2
                else:                                              # consonant: lose one guess
                    guesses_remaining -= 1
                print('Oops! That letter is not in my word:', get_guessed_word(secret_word, letters_guessed))
        print('------------')

    if is_word_guessed(secret_word, letters_guessed):              # the user found the word
        print('Congratulations, you won!')
        score = guesses_remaining * len(set(secret_word))          # score = guesses left * unique letters
        print('Your total score for this game is:', score)
    else:                                                          # the user ran out of guesses
        print('Sorry, you ran out of guesses. The word was', secret_word)


# ==========================================================================
#  everything below this line turns the game into a desktop program
#      (log in / sign up, windowed game, statistics, leaderboard).
#      It uses the functions above for the game itself.
# ==========================================================================

import hashlib
import hmac
import re
import secrets
import shutil
import sqlite3
from datetime import datetime

import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox, ttk

APP_NAME = "Hangman"
APP_VERSION = "2.1"
MAX_GUESSES = 6
MAX_WARNINGS = 3
PBKDF2_ITERATIONS = 200_000

DIFFICULTIES = {
    "Easy": (3, 5),
    "Medium": (6, 8),
    "Hard": (9, 99),
    "Mixed": (3, 99),
}

# colours
BG = "#F3EFE6"
CARD = "#FFFDF8"
INK = "#2A2933"
MUTED = "#77737F"
LINE = "#DDD6C8"
ACCENT = "#C4502F"
ACCENT_DARK = "#A23F22"
GREEN = "#3B7A47"
RED = "#B83A3A"
AMBER = "#B07A12"
KEY_BG = "#ECE6DA"
KEY_HOVER = "#E2DACB"


def resource_path(name):
    """Path to a file bundled inside the exe (PyInstaller)."""
    return os.path.join(getattr(sys, "_MEIPASS", app_dir()), name)


DB_FILENAME = "hangman.db"


def _old_data_dir():
    """Where version 2.0 saved accounts (%APPDATA%\\Hangman)."""
    base = os.environ.get("APPDATA") or os.path.join(
        os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "Hangman")


def data_dir():
    """Accounts and scores are saved in a "data" folder next to the program,
    so copying the program folder to another computer takes them along.
    If that folder can't be written (e.g. inside Program Files), the user's
    %APPDATA%\\Hangman folder is used instead."""
    portable = os.path.join(app_dir(), "data")
    try:
        os.makedirs(portable, exist_ok=True)
        test = os.path.join(portable, ".write_test")
        with open(test, "w") as f:
            f.write("ok")
        os.remove(test)
    except OSError:
        portable = _old_data_dir()
        os.makedirs(portable, exist_ok=True)
        return portable

    # accounts made before this change are moved into the data folder
    new_db = os.path.join(portable, DB_FILENAME)
    old_db = os.path.join(_old_data_dir(), DB_FILENAME)
    if not os.path.exists(new_db) and os.path.isfile(old_db):
        try:
            shutil.copy2(old_db, new_db)
        except OSError:
            pass
    return portable


def choose_word_by_difficulty(difficulty):
    """Uses choose_word() on the words whose length fits the difficulty."""
    lo, hi = DIFFICULTIES.get(difficulty, (3, 99))
    pool = [w for w in wordlist if lo <= len(w) <= hi]
    return choose_word(pool or wordlist)


# --------------------------------------------------------------------------
# One round of the game: the same rules as hangman_with_hints(), but instead
# of print() and input() it returns messages so the window can show them.
# --------------------------------------------------------------------------
class HangmanRound:
    def __init__(self, secret_word):
        self.secret_word = secret_word
        self.guesses_remaining = MAX_GUESSES
        self.warnings_remaining = MAX_WARNINGS
        self.letters_guessed = []
        self.hints_used = 0
        self.finished = False

    def guess(self, guess):
        """Returns (kind, message); kind is 'hit', 'miss' or 'warning'."""
        guess = guess.lower()

        if not guess.isalpha() or len(guess) != 1:                 # CASE 1: input is not a letter
            if self.warnings_remaining > 0:
                self.warnings_remaining -= 1
                return "warning", ("Oops! That is not a valid letter. You have "
                                   f"{self.warnings_remaining} warnings left.")
            self.guesses_remaining -= 1
            return "warning", ("Oops! That is not a valid letter. You have no "
                               "warnings left so you lose one guess.")

        if guess in self.letters_guessed:                          # CASE 2: letter was already guessed
            if self.warnings_remaining > 0:
                self.warnings_remaining -= 1
                return "warning", ("Oops! You've already guessed that letter. "
                                   f"You have {self.warnings_remaining} warnings left.")
            self.guesses_remaining -= 1
            return "warning", ("Oops! You've already guessed that letter. You "
                               "have no warnings left so you lose one guess.")

        self.letters_guessed.append(guess)                         # CASE 3: a new valid letter
        if guess in self.secret_word:
            return "hit", "Good guess!"
        if guess in 'aeiou':                                       # vowel: lose two guesses
            self.guesses_remaining -= 2
            return "miss", "Oops! That letter is not in my word. (Vowel: -2 guesses)"
        self.guesses_remaining -= 1                                # consonant: lose one guess
        return "miss", "Oops! That letter is not in my word."

    def is_won(self):
        return is_word_guessed(self.secret_word, self.letters_guessed)

    def is_over(self):
        return self.is_won() or self.guesses_remaining <= 0

    def guessed_word(self):
        return get_guessed_word(self.secret_word, self.letters_guessed)

    def display_word(self):
        """'a_ _ le' -> 'A _ _ L E' (evenly spaced for the window)."""
        return " ".join(self.guessed_word().replace(" ", "")).upper()

    def available_letters(self):
        return get_available_letters(self.letters_guessed)

    def score(self):
        if not self.is_won():
            return 0
        return self.guesses_remaining * len(set(self.secret_word))   # score = guesses left * unique letters

    def wrong_count(self):
        return min(MAX_GUESSES, MAX_GUESSES - max(self.guesses_remaining, 0))


# --------------------------------------------------------------------------
# Database: user accounts and game history
# --------------------------------------------------------------------------
class Database:
    def __init__(self, path):
        self.conn = sqlite3.connect(path)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                username    TEXT NOT NULL UNIQUE COLLATE NOCASE,
                pw_hash     TEXT NOT NULL,
                salt        TEXT NOT NULL,
                iterations  INTEGER NOT NULL,
                created_at  TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS games (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                word        TEXT NOT NULL,
                difficulty  TEXT NOT NULL,
                won         INTEGER NOT NULL,
                score       INTEGER NOT NULL,
                wrong       INTEGER NOT NULL,
                hints       INTEGER NOT NULL,
                played_at   TEXT NOT NULL
            );
        """)
        self.conn.commit()

    @staticmethod
    def _hash(password, salt, iterations):
        # passwords are never saved as plain text, only as a salted hash
        return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"),
                                   bytes.fromhex(salt), iterations).hex()

    def _find_user(self, username):
        """Finds a user, ignoring upper/lower case also for Turkish letters
        (SQLite's NOCASE only works for English letters)."""
        key = username_key(username)
        for row in self.conn.execute(
                "SELECT id, username, pw_hash, salt, iterations FROM users"):
            if username_key(row[1]) == key:
                return row
        return None

    def create_user(self, username, password):
        if self._find_user(username):
            raise ValueError("That username is already taken.")
        salt = secrets.token_hex(16)
        pw_hash = self._hash(password, salt, PBKDF2_ITERATIONS)
        try:
            cur = self.conn.execute(
                "INSERT INTO users (username, pw_hash, salt, iterations, created_at)"
                " VALUES (?, ?, ?, ?, ?)",
                (username, pw_hash, salt, PBKDF2_ITERATIONS,
                 datetime.now().isoformat(timespec="seconds")))
        except sqlite3.IntegrityError:
            raise ValueError("That username is already taken.")
        self.conn.commit()
        return cur.lastrowid, username

    def verify_user(self, username, password):
        row = self._find_user(username)
        if not row:
            return None
        uid, name, pw_hash, salt, iterations = row
        if hmac.compare_digest(pw_hash, self._hash(password, salt, iterations)):
            return uid, name
        return None

    def record_game(self, user_id, rnd, difficulty):
        self.conn.execute(
            "INSERT INTO games (user_id, word, difficulty, won, score, wrong,"
            " hints, played_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (user_id, rnd.secret_word, difficulty, int(rnd.is_won()),
             rnd.score(), rnd.wrong_count(), rnd.hints_used,
             datetime.now().isoformat(timespec="seconds")))
        self.conn.commit()

    def user_stats(self, user_id):
        played, wins, best, total = self.conn.execute(
            "SELECT COUNT(*), COALESCE(SUM(won),0), COALESCE(MAX(score),0),"
            " COALESCE(SUM(score),0) FROM games WHERE user_id = ?",
            (user_id,)).fetchone()
        streak = best_streak = 0
        for (won,) in self.conn.execute(
                "SELECT won FROM games WHERE user_id = ? ORDER BY id", (user_id,)):
            streak = streak + 1 if won else 0
            best_streak = max(best_streak, streak)
        return {"played": played, "wins": wins, "best": best,
                "total": total, "streak": best_streak,
                "rate": (100 * wins / played) if played else 0}

    def recent_games(self, user_id, limit=50):
        return self.conn.execute(
            "SELECT played_at, word, difficulty, won, score FROM games"
            " WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (user_id, limit)).fetchall()

    def leaderboard(self, limit=25):
        return self.conn.execute(
            "SELECT u.username, COALESCE(SUM(g.score),0) AS total,"
            " COUNT(g.id), COALESCE(SUM(g.won),0), COALESCE(MAX(g.score),0)"
            " FROM users u LEFT JOIN games g ON g.user_id = u.id"
            " GROUP BY u.id ORDER BY total DESC, COUNT(g.id) ASC, u.username"
            " LIMIT ?", (limit,)).fetchall()

    def close(self):
        self.conn.close()


# --------------------------------------------------------------------------
# Window helpers
# --------------------------------------------------------------------------
def make_card(parent, **kw):
    return tk.Frame(parent, bg=CARD, highlightbackground=LINE,
                    highlightthickness=1, **kw)


class LinkLabel(tk.Label):
    def __init__(self, parent, text, command, **kw):
        kw.setdefault("bg", CARD)
        super().__init__(parent, text=text, fg=ACCENT, cursor="hand2", **kw)
        self.bind("<Button-1>", lambda e: command())
        self.bind("<Enter>", lambda e: self.config(fg=ACCENT_DARK))
        self.bind("<Leave>", lambda e: self.config(fg=ACCENT))


# --------------------------------------------------------------------------
# Log in / sign up screen
# --------------------------------------------------------------------------
# letters (English and Turkish), digits, dots and underscores
USERNAME_RE = re.compile(r"^[A-Za-z0-9_.çğıöşüÇĞİÖŞÜ]{3,20}$")


def username_key(name):
    """Case-insensitive form of a username: 'Şule' and 'şule' are the same
    user, and I/İ/ı/i count as the same letter so look-alike names can't be
    registered twice."""
    for ch in "İIı":
        name = name.replace(ch, "i")
    return name.lower()


class LoginFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG)
        self.app = app
        self.mode = "login"

        wrap = tk.Frame(self, bg=BG)
        wrap.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(wrap, text=APP_NAME, font=app.f_title, bg=BG,
                 fg=INK).pack()
        tk.Label(wrap, text="Find the word, save the man.", font=app.f_body,
                 bg=BG, fg=MUTED).pack(pady=(2, 18))

        card = make_card(wrap, padx=32, pady=26)
        card.pack()

        self.heading = tk.Label(card, font=app.f_h2, bg=CARD, fg=INK)
        self.heading.grid(row=0, column=0, sticky="w", pady=(0, 14))

        self.user_var = tk.StringVar()
        self.pw_var = tk.StringVar()
        self.pw2_var = tk.StringVar()
        self.show_var = tk.BooleanVar(value=False)

        tk.Label(card, text="Username", font=app.f_small, bg=CARD,
                 fg=MUTED).grid(row=1, column=0, sticky="w")
        self.user_entry = ttk.Entry(card, textvariable=self.user_var,
                                    width=32, font=app.f_body)
        self.user_entry.grid(row=2, column=0, sticky="ew", pady=(2, 10),
                             ipady=4)

        tk.Label(card, text="Password", font=app.f_small, bg=CARD,
                 fg=MUTED).grid(row=3, column=0, sticky="w")
        self.pw_entry = ttk.Entry(card, textvariable=self.pw_var, show="•",
                                  width=32, font=app.f_body)
        self.pw_entry.grid(row=4, column=0, sticky="ew", pady=(2, 10), ipady=4)

        self.pw2_label = tk.Label(card, text="Confirm password",
                                  font=app.f_small, bg=CARD, fg=MUTED)
        self.pw2_entry = ttk.Entry(card, textvariable=self.pw2_var, show="•",
                                   width=32, font=app.f_body)

        ttk.Checkbutton(card, text="Show password", variable=self.show_var,
                        command=self._toggle_show, style="Card.TCheckbutton"
                        ).grid(row=7, column=0, sticky="w", pady=(0, 6))

        self.error = tk.Label(card, text="", font=app.f_small, bg=CARD,
                              fg=RED, wraplength=300, justify="left")
        self.error.grid(row=8, column=0, sticky="w")

        self.submit = ttk.Button(card, command=self._submit,
                                 style="Accent.TButton")
        self.submit.grid(row=9, column=0, sticky="ew", pady=(8, 12))

        switch_row = tk.Frame(card, bg=CARD)
        switch_row.grid(row=10, column=0)
        self.switch_text = tk.Label(switch_row, font=app.f_small, bg=CARD,
                                    fg=MUTED)
        self.switch_text.pack(side="left")
        self.switch_link = LinkLabel(switch_row, "", self._toggle_mode,
                                     font=app.f_small_bold)
        self.switch_link.pack(side="left", padx=(4, 0))

        for w in (self.user_entry, self.pw_entry, self.pw2_entry):
            w.bind("<Return>", lambda e: self._submit())

        self._apply_mode()

    def on_show(self):
        self.pw_var.set("")
        self.pw2_var.set("")
        self.error.config(text="")
        self.after(50, self.user_entry.focus_set)

    def _toggle_show(self):
        ch = "" if self.show_var.get() else "•"
        self.pw_entry.config(show=ch)
        self.pw2_entry.config(show=ch)

    def _toggle_mode(self):
        self.mode = "register" if self.mode == "login" else "login"
        self.error.config(text="")
        self._apply_mode()

    def _apply_mode(self):
        if self.mode == "login":
            self.heading.config(text="Log in")
            self.submit.config(text="Log in")
            self.switch_text.config(text="Don't have an account?")
            self.switch_link.config(text="Sign up")
            self.pw2_label.grid_remove()
            self.pw2_entry.grid_remove()
        else:
            self.heading.config(text="Create an account")
            self.submit.config(text="Sign up")
            self.switch_text.config(text="Already have an account?")
            self.switch_link.config(text="Log in")
            self.pw2_label.grid(row=5, column=0, sticky="w")
            self.pw2_entry.grid(row=6, column=0, sticky="ew", pady=(2, 10),
                                ipady=4)

    def _submit(self):
        username = self.user_var.get().strip()
        password = self.pw_var.get()
        if self.mode == "login":
            if not username or not password:
                return self._fail("Please enter your username and password.")
            user = self.app.db.verify_user(username, password)
            if not user:
                return self._fail("Incorrect username or password.")
            self.app.login(user)
            return

        if not USERNAME_RE.match(username):
            return self._fail("Username must be 3-20 characters: letters, "
                              "digits, dots and underscores.")
        if len(password) < 6:
            return self._fail("Password must be at least 6 characters.")
        if password != self.pw2_var.get():
            return self._fail("Passwords do not match.")
        try:
            user = self.app.db.create_user(username, password)
        except ValueError as exc:
            return self._fail(str(exc))
        self.mode = "login"
        self._apply_mode()
        self.app.login(user)

    def _fail(self, msg):
        self.error.config(text=msg)
        self.pw_entry.focus_set()


# --------------------------------------------------------------------------
# Main menu
# --------------------------------------------------------------------------
class MenuFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG)
        self.app = app

        wrap = tk.Frame(self, bg=BG)
        wrap.place(relx=0.5, rely=0.5, anchor="center")

        self.hello = tk.Label(wrap, font=app.f_title, bg=BG, fg=INK)
        self.hello.pack()
        self.summary = tk.Label(wrap, font=app.f_body, bg=BG, fg=MUTED)
        self.summary.pack(pady=(4, 20))

        card = make_card(wrap, padx=32, pady=24)
        card.pack()

        tk.Label(card, text="Difficulty", font=app.f_small_bold, bg=CARD,
                 fg=INK).grid(row=0, column=0, sticky="w")
        self.diff_var = tk.StringVar(value=app.difficulty)
        diff_row = tk.Frame(card, bg=CARD)
        diff_row.grid(row=1, column=0, sticky="w", pady=(4, 4))
        for name, (lo, hi) in DIFFICULTIES.items():
            ttk.Radiobutton(diff_row, text=name, value=name,
                            variable=self.diff_var, style="Card.TRadiobutton"
                            ).pack(side="left", padx=(0, 16))
        tk.Label(card, text="Easy: 3-5 letters · Medium: 6-8 · Hard: 9+",
                 font=app.f_small, bg=CARD, fg=MUTED
                 ).grid(row=2, column=0, sticky="w")
        tk.Label(card, text=f"Word list: {WORD_SOURCE} ({len(wordlist)} words)",
                 font=app.f_small, bg=CARD, fg=MUTED
                 ).grid(row=3, column=0, sticky="w", pady=(2, 18))

        ttk.Button(card, text="New game", style="Accent.TButton",
                   command=self._play).grid(row=4, column=0, sticky="ew")
        ttk.Button(card, text="Statistics & leaderboard",
                   command=lambda: app.show("stats")
                   ).grid(row=5, column=0, sticky="ew", pady=(10, 0))
        ttk.Button(card, text="Log out", style="Ghost.TButton",
                   command=app.logout).grid(row=6, column=0, sticky="ew",
                                            pady=(10, 0))

    def on_show(self):
        s = self.app.db.user_stats(self.app.user[0])
        self.hello.config(text=f"Hello, {self.app.user[1]}")
        if s["played"]:
            self.summary.config(
                text=f"{s['played']} games · {s['wins']} wins · "
                     f"{s['total']} points total")
        else:
            self.summary.config(text="Ready for your first game?")

    def _play(self):
        self.app.difficulty = self.diff_var.get()
        self.app.new_game()


# --------------------------------------------------------------------------
# Game screen
# --------------------------------------------------------------------------
class GameFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG)
        self.app = app
        self.round = None
        self.key_buttons = {}

        top = tk.Frame(self, bg=BG)
        top.pack(fill="x", padx=24, pady=(16, 8))
        ttk.Button(top, text="← Menu", style="Ghost.TButton",
                   command=self._back).pack(side="left")
        self.info = tk.Label(top, font=app.f_small, bg=BG, fg=MUTED)
        self.info.pack(side="right")

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=24, pady=(0, 20))
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        # left: the gallows
        left = make_card(body)
        left.grid(row=0, column=0, sticky="ns", padx=(0, 16))
        self.canvas = tk.Canvas(left, width=300, height=380, bg=CARD,
                                highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)
        self.lives_lbl = tk.Label(left, font=app.f_body_bold, bg=CARD, fg=INK)
        self.lives_lbl.pack()
        self.warn_lbl = tk.Label(left, font=app.f_small, bg=CARD, fg=MUTED)
        self.warn_lbl.pack(pady=(2, 14))

        # right: word, message, keyboard
        right = make_card(body, padx=24, pady=20)
        right.grid(row=0, column=1, sticky="nsew")
        right.columnconfigure(0, weight=1)

        self.len_lbl = tk.Label(right, font=app.f_small, bg=CARD, fg=MUTED)
        self.len_lbl.grid(row=0, column=0, sticky="w")
        self.word_lbl = tk.Label(right, font=app.f_word, bg=CARD, fg=INK)
        self.word_lbl.grid(row=1, column=0, pady=(10, 6))
        self.msg_lbl = tk.Label(right, font=app.f_body, bg=CARD, fg=MUTED)
        self.msg_lbl.grid(row=2, column=0, pady=(0, 14))

        # on-screen keyboard, one button per letter
        self.kb_frame = tk.Frame(right, bg=CARD)
        self.kb_frame.grid(row=3, column=0)
        letters = string.ascii_lowercase
        for r in range(0, len(letters), 9):
            row = tk.Frame(self.kb_frame, bg=CARD)
            row.pack(pady=3)
            for letter in letters[r:r + 9]:
                btn = tk.Button(
                    row, text=letter.upper(), width=3, font=app.f_key,
                    relief="flat", bd=0, bg=KEY_BG, fg=INK,
                    activebackground=KEY_HOVER, disabledforeground="white",
                    cursor="hand2", command=lambda l=letter: self.guess(l))
                btn.pack(side="left", padx=3, ipady=5)
                self.key_buttons[letter] = btn

        # game-over panel (takes the keyboard's place)
        self.result = tk.Frame(right, bg=CARD)
        self.result_title = tk.Label(self.result, font=app.f_h1, bg=CARD)
        self.result_title.pack()
        self.result_detail = tk.Label(self.result, font=app.f_body, bg=CARD,
                                      fg=INK)
        self.result_detail.pack(pady=(4, 16))
        btns = tk.Frame(self.result, bg=CARD)
        btns.pack()
        ttk.Button(btns, text="Play again  (Enter)", style="Accent.TButton",
                   command=self.app.new_game).pack(side="left", padx=6)
        ttk.Button(btns, text="Back to menu",
                   command=lambda: self.app.show("menu")).pack(side="left",
                                                                padx=6)

        # hint
        hint_row = tk.Frame(right, bg=CARD)
        hint_row.grid(row=5, column=0, sticky="ew", pady=(18, 4))
        self.hint_btn = ttk.Button(hint_row, text="Show hint  (*)",
                                   command=self.show_hint)
        self.hint_btn.pack(side="left")
        tk.Label(hint_row, text="Lists the words that match the letters "
                 "revealed so far.", font=app.f_small, bg=CARD, fg=MUTED
                 ).pack(side="left", padx=10)
        self.hint_text = tk.Text(right, height=4, wrap="word", bg=BG, fg=INK,
                                 relief="flat", font=app.f_small, padx=10,
                                 pady=8, highlightthickness=0)
        self.hint_text.grid(row=6, column=0, sticky="ew")
        self.hint_text.config(state="disabled")
        self.hint_open = False

    def on_show(self):
        self.focus_set()

    def start(self, secret_word, difficulty):
        self.round = HangmanRound(secret_word)
        self.difficulty = difficulty
        self.result.grid_remove()
        self.kb_frame.grid()
        self.hint_btn.state(["!disabled"])
        self.hint_open = False
        self._set_hint("")
        self.info.config(text=f"{difficulty} · Player: {self.app.user[1]}")
        self.len_lbl.config(text=f"I am thinking of a word that is "
                                 f"{len(secret_word)} letters long.")
        self._message("Pick a letter or type it on your keyboard.", MUTED)
        self._refresh()

    # -- game flow -----------------------------------------------------------
    def on_key(self, event):
        rnd = self.round
        if not rnd:
            return
        if rnd.finished:
            if event.keysym in ("Return", "KP_Enter"):
                self.app.new_game()
            return
        ch = event.char
        if ch == "*":
            self.show_hint()
        elif ch and ch.lower() in string.ascii_lowercase:
            self.guess(ch.lower())
        # other keys (Shift, arrows, digits...) are ignored in the window

    def guess(self, letter):
        rnd = self.round
        if not rnd or rnd.finished:
            return
        kind, msg = rnd.guess(letter)
        self._message(msg, {"hit": GREEN, "miss": RED}.get(kind, AMBER))
        if self.hint_open:
            self._show_matches()
        self._refresh()
        if rnd.is_over():
            self._finish()

    def _finish(self):
        rnd = self.round
        rnd.finished = True
        self.app.db.record_game(self.app.user[0], rnd, self.difficulty)
        word = rnd.secret_word.upper()
        if rnd.is_won():
            self.result_title.config(text="Congratulations, you won!", fg=GREEN)
            self.result_detail.config(
                text=f"Your total score for this game is: {rnd.score()}  "
                     f"({rnd.guesses_remaining} guesses left × "
                     f"{len(set(rnd.secret_word))} unique letters)")
            self._message("You found the word.", GREEN)
        else:
            self.result_title.config(text="You lost", fg=RED)
            self.result_detail.config(
                text=f"Sorry, you ran out of guesses. The word was {word}.")
            self._message("No guesses left.", RED)
            self.word_lbl.config(text=" ".join(word), fg=RED)
        self.hint_btn.state(["disabled"])
        self.kb_frame.grid_remove()
        self.result.grid(row=3, column=0)
        self._draw()

    def show_hint(self):
        rnd = self.round
        if not rnd or rnd.finished:
            return
        rnd.hints_used += 1
        self.hint_open = True
        self._show_matches()

    def _show_matches(self):
        matches = get_possible_matches(self.round.guessed_word())
        if not matches:
            self._set_hint("No matches found")
            return
        shown = matches[:80]
        text = (f"Possible word matches are ({len(matches)}): "
                + ", ".join(w.upper() for w in shown))
        if len(matches) > len(shown):
            text += f" … and {len(matches) - len(shown)} more"
        self._set_hint(text)

    def _set_hint(self, text):
        self.hint_text.config(state="normal")
        self.hint_text.delete("1.0", "end")
        self.hint_text.insert("1.0", text)
        self.hint_text.config(state="disabled")

    def _back(self):
        rnd = self.round
        if rnd and not rnd.finished and rnd.letters_guessed:
            if not messagebox.askyesno(
                    APP_NAME, "This game will be abandoned and not saved.\n"
                              "Go back to the menu?", parent=self):
                return
        self.app.show("menu")

    # -- drawing -------------------------------------------------------------
    def _message(self, text, color):
        self.msg_lbl.config(text=text, fg=color)

    def _refresh(self):
        rnd = self.round
        self.word_lbl.config(text=rnd.display_word(), fg=INK)
        left = max(rnd.guesses_remaining, 0)
        self.lives_lbl.config(text=f"Guesses left: {left} / {MAX_GUESSES}",
                              fg=RED if left <= 2 else INK)
        self.warn_lbl.config(
            text=f"Warnings left: {rnd.warnings_remaining} / {MAX_WARNINGS}")

        # colour the keys: available letters come from get_available_letters()
        available = rnd.available_letters()
        for letter, btn in self.key_buttons.items():
            if letter in available and not rnd.is_over():
                btn.config(state="normal", bg=KEY_BG, cursor="hand2")
            elif letter in available:
                btn.config(state="disabled", bg=KEY_BG, cursor="arrow",
                           disabledforeground=LINE)
            else:
                hit = letter in rnd.secret_word
                btn.config(state="disabled", bg=GREEN if hit else RED,
                           cursor="arrow", disabledforeground="white")
        self._draw()

    def _draw(self):
        c = self.canvas
        c.delete("all")
        wood, rope, body = "#6B5440", ACCENT, INK
        c.create_line(30, 360, 200, 360, width=6, fill=wood, capstyle="round")
        c.create_line(70, 360, 70, 40, width=6, fill=wood, capstyle="round")
        c.create_line(70, 40, 200, 40, width=6, fill=wood, capstyle="round")
        c.create_line(70, 90, 120, 40, width=4, fill=wood, capstyle="round")
        c.create_line(200, 40, 200, 80, width=3, fill=rope)

        rnd = self.round
        wrong = rnd.wrong_count() if rnd else 0
        lost = bool(rnd and rnd.finished and not rnd.is_won())
        w = 4
        if wrong >= 1:  # head
            c.create_oval(176, 80, 224, 128, width=w, outline=body)
            if lost:
                for dx in (-9, 9):
                    x = 200 + dx
                    c.create_line(x - 4, 97, x + 4, 105, width=2, fill=body)
                    c.create_line(x - 4, 105, x + 4, 97, width=2, fill=body)
                c.create_arc(188, 110, 212, 124, start=0, extent=180,
                             style="arc", width=2, outline=body)
        if wrong >= 2:  # body
            c.create_line(200, 128, 200, 230, width=w, fill=body, capstyle="round")
        if wrong >= 3:  # left arm
            c.create_line(200, 150, 162, 195, width=w, fill=body, capstyle="round")
        if wrong >= 4:  # right arm
            c.create_line(200, 150, 238, 195, width=w, fill=body, capstyle="round")
        if wrong >= 5:  # left leg
            c.create_line(200, 230, 168, 300, width=w, fill=body, capstyle="round")
        if wrong >= 6:  # right leg
            c.create_line(200, 230, 232, 300, width=w, fill=body, capstyle="round")
        if rnd and rnd.finished and rnd.is_won():
            c.create_text(150, 330, text="Saved!", fill=GREEN,
                          font=self.app.f_body_bold)


# --------------------------------------------------------------------------
# Statistics and leaderboard
# --------------------------------------------------------------------------
class StatsFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG)
        self.app = app

        top = tk.Frame(self, bg=BG)
        top.pack(fill="x", padx=24, pady=(16, 8))
        ttk.Button(top, text="← Menu", style="Ghost.TButton",
                   command=lambda: app.show("menu")).pack(side="left")
        tk.Label(top, text="Statistics", font=app.f_h2, bg=BG,
                 fg=INK).pack(side="left", padx=16)

        self.notebook = nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True, padx=24, pady=(4, 20))

        mine = tk.Frame(nb, bg=CARD, padx=20, pady=16)
        nb.add(mine, text="  My games  ")
        self.tiles = {}
        tiles = tk.Frame(mine, bg=CARD)
        tiles.pack(fill="x")
        for i, (key, label) in enumerate([
                ("played", "Games"), ("wins", "Wins"), ("rate", "Win rate"),
                ("best", "Best score"), ("total", "Total points"),
                ("streak", "Longest streak")]):
            tile = tk.Frame(tiles, bg=BG, padx=14, pady=10)
            tile.grid(row=0, column=i, sticky="ew", padx=(0, 10))
            tiles.columnconfigure(i, weight=1)
            val = tk.Label(tile, text="0", font=app.f_h1, bg=BG, fg=INK)
            val.pack(anchor="w")
            tk.Label(tile, text=label, font=app.f_small, bg=BG,
                     fg=MUTED).pack(anchor="w")
            self.tiles[key] = val

        tk.Label(mine, text="Recent games", font=app.f_small_bold, bg=CARD,
                 fg=INK).pack(anchor="w", pady=(18, 6))
        self.recent = self._tree(mine, [
            ("date", "Date", 150), ("word", "Word", 180),
            ("diff", "Difficulty", 110), ("result", "Result", 110),
            ("score", "Score", 80)])

        board = tk.Frame(nb, bg=CARD, padx=20, pady=16)
        nb.add(board, text="  Leaderboard  ")
        tk.Label(board, text="All players on this computer, ranked by total "
                 "points", font=app.f_small, bg=CARD, fg=MUTED
                 ).pack(anchor="w", pady=(0, 8))
        self.board = self._tree(board, [
            ("rank", "Rank", 60), ("user", "Player", 200),
            ("total", "Total points", 120), ("played", "Games", 80),
            ("wins", "Wins", 90), ("best", "Best", 80)])
        self.board.tag_configure("me", background="#F6E3DA")

    def _tree(self, parent, cols):
        frame = tk.Frame(parent, bg=CARD)
        frame.pack(fill="both", expand=True)
        tree = ttk.Treeview(frame, columns=[c[0] for c in cols],
                            show="headings", height=10)
        for key, title, width in cols:
            tree.heading(key, text=title, anchor="w")
            tree.column(key, width=width, anchor="w")
        sb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        return tree

    def on_show(self):
        uid, name = self.app.user
        s = self.app.db.user_stats(uid)
        for key, lbl in self.tiles.items():
            lbl.config(text=f"{s[key]:.0f}%" if key == "rate" else str(s[key]))

        self.recent.delete(*self.recent.get_children())
        for played_at, word, diff, won, score in self.app.db.recent_games(uid):
            try:
                date = datetime.fromisoformat(played_at).strftime("%Y-%m-%d %H:%M")
            except ValueError:
                date = played_at
            self.recent.insert("", "end", values=(
                date, word.upper(), diff, "Won" if won else "Lost", score))

        self.board.delete(*self.board.get_children())
        for i, (user, total, played, wins, best) in enumerate(
                self.app.db.leaderboard(), start=1):
            tags = ("me",) if username_key(user) == username_key(name) else ()
            self.board.insert("", "end", tags=tags,
                              values=(i, user, total, played, wins, best))


# --------------------------------------------------------------------------
# The application window
# --------------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self, db_path=None):
        super().__init__()
        self.title(APP_NAME)
        self.configure(bg=BG)
        self.minsize(900, 640)
        self._center(980, 680)

        self.db = Database(db_path or os.path.join(data_dir(), DB_FILENAME))
        self.user = None
        self.difficulty = "Medium"
        self.current = None

        self._setup_style()
        self._set_icon()
        self._build_menubar()

        container = tk.Frame(self, bg=BG)
        container.pack(fill="both", expand=True)
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)
        self.frames = {}
        for name, cls in (("login", LoginFrame), ("menu", MenuFrame),
                          ("game", GameFrame), ("stats", StatsFrame)):
            frame = cls(container, self)
            frame.grid(row=0, column=0, sticky="nsew")
            self.frames[name] = frame

        self.bind_all("<Key>", self._on_key)
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.show("login")

    def _center(self, w, h):
        self.update_idletasks()
        x = max(0, (self.winfo_screenwidth() - w) // 2)
        y = max(0, (self.winfo_screenheight() - h) // 3)
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _setup_style(self):
        families = set(tkfont.families(self))
        fam = next((f for f in ("Segoe UI", "Inter", "Helvetica Neue",
                                "DejaVu Sans", "Helvetica") if f in families),
                   "TkDefaultFont")
        mono = next((f for f in ("Cascadia Mono", "Consolas", "DejaVu Sans Mono",
                                 "Courier New") if f in families), fam)
        F = lambda size, weight="normal", family=fam: tkfont.Font(
            family=family, size=size, weight=weight)
        self.f_title = F(26, "bold")
        self.f_h1 = F(20, "bold")
        self.f_h2 = F(15, "bold")
        self.f_body = F(11)
        self.f_body_bold = F(11, "bold")
        self.f_small = F(9)
        self.f_small_bold = F(9, "bold")
        self.f_key = F(12, "bold")
        self.f_word = F(30, "bold", mono)

        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure(".", font=self.f_body, background=BG, foreground=INK)
        s.configure("TButton", padding=(14, 8), background=KEY_BG,
                    foreground=INK, borderwidth=0, focuscolor=KEY_BG)
        s.map("TButton", background=[("active", KEY_HOVER),
                                     ("disabled", "#EEEAE2")],
              foreground=[("disabled", "#B5B0A8")])
        s.configure("Accent.TButton", background=ACCENT, foreground="white",
                    font=self.f_body_bold, focuscolor=ACCENT)
        s.map("Accent.TButton", background=[("active", ACCENT_DARK)])
        s.configure("Ghost.TButton", background=BG, foreground=MUTED,
                    focuscolor=BG, padding=(8, 6))
        s.map("Ghost.TButton", background=[("active", KEY_BG)],
              foreground=[("active", INK)])
        s.configure("TEntry", fieldbackground="white", bordercolor=LINE,
                    lightcolor=LINE, darkcolor=LINE, padding=6)
        s.map("TEntry", bordercolor=[("focus", ACCENT)],
              lightcolor=[("focus", ACCENT)])
        for name in ("Card.TCheckbutton", "Card.TRadiobutton"):
            s.configure(name, background=CARD, foreground=INK,
                        font=self.f_body, focuscolor=CARD)
            s.map(name, background=[("active", CARD)],
                  indicatorcolor=[("selected", ACCENT), ("!selected", "white")])
        s.configure("TNotebook", background=BG, borderwidth=0)
        s.configure("TNotebook.Tab", padding=(10, 6), background=KEY_BG,
                    foreground=MUTED, borderwidth=0)
        s.map("TNotebook.Tab", background=[("selected", CARD)],
              foreground=[("selected", INK)])
        s.configure("Treeview", background=CARD, fieldbackground=CARD,
                    foreground=INK, rowheight=26, borderwidth=0)
        s.configure("Treeview.Heading", background=BG, foreground=MUTED,
                    font=self.f_small_bold, borderwidth=0, padding=(6, 6))
        s.map("Treeview", background=[("selected", "#EBD3C7")],
              foreground=[("selected", INK)])

    def _set_icon(self):
        ico = resource_path("icon.ico")
        try:
            if sys.platform.startswith("win") and os.path.isfile(ico):
                self.iconbitmap(default=ico)
        except tk.TclError:
            pass

    def _build_menubar(self):
        bar = tk.Menu(self)
        self.m_game = tk.Menu(bar, tearoff=False)
        self.m_game.add_command(label="New game", accelerator="Ctrl+N",
                                command=self._menu_new_game)
        self.m_game.add_command(label="Statistics",
                                command=lambda: self.user and self.show("stats"))
        self.m_game.add_separator()
        self.m_game.add_command(label="Log out (switch user)",
                                command=self.logout)
        self.m_game.add_command(label="Exit", command=self.on_close)
        bar.add_cascade(label="Game", menu=self.m_game)

        m_help = tk.Menu(bar, tearoff=False)
        m_help.add_command(label="How to play", command=self._how_to)
        m_help.add_command(label="About", command=self._about)
        bar.add_cascade(label="Help", menu=m_help)
        self.config(menu=bar)
        self.bind_all("<Control-n>", lambda e: self._menu_new_game())
        self._update_menu()

    def _update_menu(self):
        state = "normal" if self.user else "disabled"
        for idx in (0, 1, 3):
            self.m_game.entryconfig(idx, state=state)

    def show(self, name):
        frame = self.frames[name]
        self.current = name
        if hasattr(frame, "on_show"):
            frame.on_show()
        frame.tkraise()

    def login(self, user):
        self.user = user
        self._update_menu()
        self.show("menu")

    def _game_in_progress(self):
        rnd = self.frames["game"].round
        return (self.current == "game" and rnd and not rnd.finished
                and rnd.letters_guessed)

    def logout(self):
        if not self.user:
            return
        if self._game_in_progress() and not messagebox.askyesno(
                APP_NAME, "This game will be abandoned. Log out anyway?"):
            return
        self.user = None
        self.frames["game"].round = None
        self._update_menu()
        self.show("login")

    def new_game(self):
        secret_word = choose_word_by_difficulty(self.difficulty)
        self.frames["game"].start(secret_word, self.difficulty)
        self.show("game")

    def _menu_new_game(self):
        if not self.user:
            return
        if self._game_in_progress() and not messagebox.askyesno(
                APP_NAME, "This game will be abandoned. Start a new one?"):
            return
        self.new_game()

    def _on_key(self, event):
        if self.current == "game":
            self.frames["game"].on_key(event)

    def _how_to(self):
        messagebox.showinfo("How to play", (
            "The computer picks a secret word and you guess it letter by "
            "letter.\n\n"
            f"• You start with {MAX_GUESSES} guesses.\n"
            "• A wrong consonant costs 1 guess, a wrong vowel costs 2.\n"
            "• Guessing the same letter again costs a warning "
            f"({MAX_WARNINGS} warnings); after that it costs a guess.\n"
            "• The hint (* key) lists every word that matches the letters "
            "revealed so far.\n\n"
            "Score = guesses left × number of unique letters in the word\n\n"
            "Use the on-screen keys or your keyboard."))

    def _about(self):
        messagebox.showinfo("About", (
            f"{APP_NAME} {APP_VERSION}\n\n"
            "User accounts and game history are saved in:\n"
            f"{os.path.join(data_dir(), DB_FILENAME)}\n\n"
            "Copy the whole program folder (with the data folder) to another "
            "computer to take your accounts and scores with you.\n\n"
            "Put words.txt in the same folder as the program to use your own "
            "word list."))

    def on_close(self):
        try:
            self.db.close()
        finally:
            self.destroy()


def main():
    app = App()
    app.mainloop()



if __name__ == "__main__":
    if "--console" in sys.argv:                                     #  the original console game
        secret_word = choose_word(wordlist)
        hangman_with_hints(secret_word)
        input('\nPress Enter to exit...')
    else:                                                           #  the desktop program
        main()
