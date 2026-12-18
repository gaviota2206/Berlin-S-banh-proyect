##On this scetion the incidents, to show the user to get informed abput any chage on the regular schedule

class Incident:   ## define the categories and change the names to identify them better
    def __init__(self, id_incident, id_train, incident_type, resolved):
        self.id_incident = id_incident    ##here to identify wich object its choose
        self.id_train = id_train
        self.incident_type = incident_type
        self.resolved = resolved

    def __str__(self):   ### use to show up the class we want
        return f"incident {self.id_incident}, train {self.id_train}, incident_type {self.incident_type}, resolved {self.resolved}"
 

       #### Now here to save all the information with the name changed
def to_dict(self):
    return {
        "id_incident": self.id_incident,
        "id_train": self.id_train,
        "incident_type": self.incident_type,
        "resolved": self.resolved,
    }

def from_dict(dictionary):
    return incident(
        dictionary["id_incident"],
        dictionary["id_train"],
        dictionary["incident_type"],
        dictionary["resolved"] == "True",  ### here bool use to delimt options between (yes/no)
    )
    