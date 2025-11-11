friends = []

def enter():
    processing = True

    while processing:
        try:
            route = int(input('Choose an option:\n'
                                 '1. Add new friend\n'
                                 '2. Show all friends\n'
                                 '3. Find a friend\n'
                                 '4. Show all cities\n'
                                 '5. Exit\n'))
        except ValueError:
            print('Please enter a number.')
            continue

        processing = choose_route(route)

def choose_route(route: int):
    routes_dict = {
        1: add_friend,
        2: show_all_friends,
        3: find_friend_by_name,
        4: show_all_cities,
    }

    if routes_dict.get(route):
        routes_dict.get(route)()
        return True
    else:
        return False

def add_friend():
    friend_name = input('Enter your friend\'s name: ')
    friend_city = input('Enter your friend\'s city: ')

    friends.append({'name': friend_name, 'city': friend_city})

def show_all_friends():
    if len(friends) > 0:
        for friend in friends:
            print(f'{friend["name"]} is living in {friend["city"]}')
    else:
        print('No friends\n')

def find_friend_by_name():
    friend_name = input('Enter your friend\'s name: ')

    friend = list(filter(lambda f: f['name'] == friend_name, friends))

    if len(friend) > 0:
        print(f'{friend[0]["name"]} is living in {friend[0]["city"]}\n')
    else:
        print('Not found\n')

def show_all_cities():
    cities = {friend['city'] for friend in friends}

    print(', '.join(cities) if len(cities) > 0 else 'Not found\n')

if __name__ == '__main__':
    enter()
