import string
import wikipedia
import colorama
import os
import sys
import time
def typingInput(text):
  for character in text:
    sys.stdout.write(character)
    sys.stdout.flush()
    time.sleep(0.05)
  value = input()  
  return value  
ascii_art = r"""
 _____                                                                                                      _____ 
( ___ )----------------------------------------------------------------------------------------------------( ___ )
 |   |                                                                                                      |   | 
 |   |  █████   ███   █████  ███  █████       ███   █████████             ███      █████                    |   | 
 |   | ░░███   ░███  ░░███  ░░░  ░░███       ░░░   ███░░░░░███           ░░░      ░░███                     |   | 
 |   |  ░███   ░███   ░███  ████  ░███ █████ ████ ░███    ░░░  ████████  ████   ███████   ██████  ████████  |   | 
 |   |  ░███   ░███   ░███ ░░███  ░███░░███ ░░███ ░░█████████ ░░███░░███░░███  ███░░███  ███░░███░░███░░███ |   | 
 |   |  ░░███  █████  ███   ░███  ░██████░   ░███  ░░░░░░░░███ ░███ ░███ ░███ ░███ ░███ ░███████  ░███ ░░░  |   | 
 |   |   ░░░█████░█████░    ░███  ░███░░███  ░███  ███    ░███ ░███ ░███ ░███ ░███ ░███ ░███░░░   ░███      |   | 
 |   |     ░░███ ░░███      █████ ████ █████ █████░░█████████  ░███████  █████░░████████░░██████  █████     |   | 
 |   |      ░░░   ░░░      ░░░░░ ░░░░ ░░░░░ ░░░░░  ░░░░░░░░░   ░███░░░  ░░░░░  ░░░░░░░░  ░░░░░░  ░░░░░      |   | 
 |   |                                                         ░███                                         |   | 
 |   |                                                         █████                                        |   | 
 |   |                                                        ░░░░░                                         |   | 
 |___|                                                                                                      |___| 
(_____)----------------------------------------------------------------------------------------------------(_____)
"""
class WikiScraper:
    def summary():
        topic = input("Enter a topic to search on Wikipedia: ")
        try:
            summary = wikipedia.summary(topic)
            print(colorama.Fore.GREEN + "Summary of " + topic + ":" + colorama.Style.RESET_ALL)
            print(summary)
        except wikipedia.exceptions.DisambiguationError as e:
            print(colorama.Fore.YELLOW + "The topic is ambiguous. Please choose one of the following options:" + colorama.Style.RESET_ALL)
            for option in e.options:
                print("- " + option)
        except wikipedia.exceptions.PageError:
            print(colorama.Fore.RED + "The page does not exist. Please try another topic." + colorama.Style.RESET_ALL)
    def search():
        query = input("Enter a search query for Wikipedia: ")
        results = wikipedia.search(query)
        if results:
            print(colorama.Fore.GREEN + "Search results for '" + query + "':" + colorama.Style.RESET_ALL)
            for result in results:
                print("- " + result)
        else:
            print(colorama.Fore.YELLOW + "No results found for '" + query + "'." + colorama.Style.RESET_ALL)
print(ascii_art)
print("Choose your language [like: PL or EN]: ")
language = input().strip().lower()
wikipedia.set_lang(language)
while True:
    command = input("[search] >").lower()
    result = wikipedia.summary(command)
    typingInput(result)