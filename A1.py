import requests
def random_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    if response.status_code == 200:
        joke = response.json()
        print(f"{joke['setup']} \n{joke['punchline']}")
    else:
        print("Failed to fetch a joke.")
def main():
    print("Here`s a random joke for you:")
    while True:
        user_input = input("press Enter to get a new joke or type 'exit' to quit: ").strip().lower()
        if user_input == 'exit':
            print("Goodbye!")
            break
        joke= random_joke()
        print(joke)
if __name__ == "__main__":
    main()