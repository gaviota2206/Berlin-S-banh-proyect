# the name of the train, so helpful to identy the correct train the user need

class Train:
    def __init__(self, id_train, model, capacity, status):
        self.id_train = id_train #here to identify wich object its choose
        self.model = model
        self.capacity = capacity
        self.status = status

    def __str__(self):   #  # use to show up the class we want
        return f"Train {self.id_train}, model {self.model}, capacity {self.capacity}, status {self.status}"
 
         ## Now here to save all the information with the name changed
def to_dict(self):
    return {
        "id_train": self.id_train,
        "model": self.model,
        "capacity": self.capacity,
        "status": self.status
    }
    
def from_dict(dictionary):
    return Train(
        dictionary["id_train"],
        dictionary["model"],
        dictionary["capacity"],
        dictionary["status"],
    )
