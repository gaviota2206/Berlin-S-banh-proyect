class Incident:
    def __init__(self, id_incident, id_train, incident_type, resolved):
        self.id_incident = id_incident
        self.id_train = id_train
        self.incident_type = incident_type
        self.resolved = resolved

    def __str__(self):
        return f"incident {self.id_incident}, train {self.id_train}, incident_type {self.incident_type}, resolved {self.resolved}"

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
        dictionary["resolved"] == "True",
    )
    