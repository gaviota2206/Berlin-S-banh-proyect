class Schedule:
    def __init__(self, id_schedule, id_train, id_station, arrival_time, departure_time):
        self.id_schedule = id_schedule
        self.id_train = id_train
        self.id_station = id_station
        self.arrival_time = arrival_time
        self.departure_time = departure_time

    def __str__(self):
        return (f"schedule {self.id_schedule}, id_train {self.id_train}, id_station {self.id_station}, arrival_time {self.arrival_time}, departure_time {self.departure_time}")
    def es_accessible (self):
        return self.accesible

    def to_dict (self):
        return {
        "id_schedule": self.id_schedule,
        "id_train": self.id_train,
        "id_station": self.id_station,
        "arrival_time": self.arrival_time,
        "departure_time": self.departure_time,
        }
    
    def from_dict(dictionary):
        return schedule(
        dictionary["id_schedule"],
        dictionary["id_train"],
        dictionary["id_station"],
        dictionary["arrival_time"],
        dictionary["dparture_time"],
        )
