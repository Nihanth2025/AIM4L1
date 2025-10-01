import requests
def get_random_joke():
    url="https://official-joke-api.appspot.com/random_joke"
    response=requests.get(url)
    if response.status_code==200:
        print("full JSON response: , {response.json()}")

        joke_data=response.json()
        return f"{joke_data['setup']} {joke_data['punchline']}"
    else:
        return "Failed to fetch joke"
def main():
    print("Welcome to random joke generator")
    while True:
        user_input=input("Press enter to get a random joke or type 'quit' to exit: ")
        if user_input.lower()=='quit':
            print("Goodbye!")
            break
        joke=get_random_joke()
        print(joke)
if __name__=="__main__":
    main()