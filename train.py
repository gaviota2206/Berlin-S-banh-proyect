#here we gonna define the categories of each train 

class Train:
    def __init__(self, id_train, model, capacity, status):
        self.id_train = id_train
        self.model = model
        self.capacity = capacity
        self.status = status

    def __str__(self):
        return f"Train {self.id_train}, model {self.model}, capacity {self.capacity}, status {self.status}"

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
