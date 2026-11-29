class User:
    def __init__(self, user_name, user_username, user_password):
        self.name = user_name
        self.username = user_username
        self.__password = user_password
            # __password is hidden variable
    def change_username(self):
        old_user = self.username
        self.username = input("What would you like your username to be?")
    def change_password(self):
        answered_password = input("Type in your old password ")
        if answered_password == self.__password:
            self.__password = input("Type in what you would like your new password to be ")
            print(self.__password)

        
    
sayan = User("Sayan","Sayan234", "password2")
        
print(sayan.name)
sayan.change_username()
print(sayan.username)
sayan.change_password()

class Shape: 
    def __init__(self, edges, all_interior_angles):
        self.edges = edges
        self.all_interior_angles = all_interior_angles
    def display_properties(self):
        print(self.edges)
        print(self.all_interior_angles)
pentagon = Shape(5, 720)
pentagon.display_properties()