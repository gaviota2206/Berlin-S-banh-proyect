# Define the class station, to know better from which station the train drives and where it arrives

class Station:  ##define the categories of the class
    def __init__(self, id_station, name, zone, accesible, line):
        self.id_station = id_station #here to identify wich object its choose
        self.name = name
        self.zone = zone 
        self.accesible = accesible
        self.line = line 
    
    def __str__(self):   # # use to show up the class we want
        return f"station {self.name}, zone {self.zone}, line {self.line}"
    def es_accessible(self):
        return self.accesible

        # # Now here to save all the information with the name changed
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
