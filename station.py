# Define the class station with its different categories

class Station: 
    def __init__(self, id_station, name, zone, accesible, line):
        self.id_station = id_station
        self.name = name
        self.zone = zone 
        self.accesible = accesible
        self.line = line 
    
    def __str__(self): 
        return f"station {self.name}, zone {self.zone}, line {self.line}"
    def es_accessible(self):
        return self.accesible

    def to_dict(self):
        return {
        "id_station": self.id_station,
        "name": self.name,
        "zone": self.zone,
        "accesible": self.accesible,
        "line": self.line,
        }

def from_dict(dictioanrio):
    return Station(
        dictionary["id_station"],
        dictionary["name"],
        dictionary["zone"],
        dictionary["accesible"] == "True",
        dictionary["line"],
    )
