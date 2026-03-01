class room: 
    def __init__(self, name, password, max_size, admin):
        self.name = name 
        self.max_size = max_size 
        self.admin = admin
        self.users = [admin]
        self.password = password
        self.size = 1
        self.movie = None

    def get_name(self):
        return self.name

    def get_max_size(self):
        return self.max_size

    def get_admin(self):
        return self.admin

    def set_admin(self, admin):
        self.admin = admin 

    def get_users(self):
        return self.users

    def add_user(self, user):
        self.users.append(user)
        self.size += 1

    def remove_user(self, user):
        if user in self.users:
            self.users.remove(user)
        else:
            return 1

    def get_movie(self):
        return self.movie

    def set_movie(self, movie):
        self.movie = movie

class rooms:
    def __init__(self):
        self.rooms = []
    def get_rooms(self):
        return self.rooms
    def add_room(self, room): 
        self.rooms.append(room)
    def remove_room(self, room):
        if room in self.rooms:
            self.rooms.remove(room)



