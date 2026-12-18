#Here I will create the data for the stations

from station import Station
stations1 = Station(1, "S Adlershof", "B", True,"S46, S8, S85, S9")
stations2 = Station(2, "S Ahrenfelde", "B", True, "S7")
stations3 = Station(3, "S Alexanderplatz", "A", True, "S3, S5, S7, S9")
stations4 = Station(4, "S Alt-Reinickendorf", "B", True, "S25")
stations5 = Station(5, "S Altiglienicke", "B", True, "S85, S9")
stations6 = Station(6, "S Anhalter Bahnohof", "A", True, "S1, S2, S25, S26")
stations7 = Station(7, "S Attilastrasse", "B", True, "S2")
stations8 = Station(8, "S Babelsberg", "C", True, "S7")
stations9 = Station(9, "S Baumschulenweg", "B", True, "S46, S47, S8, S85, S9")
stations10 = Station(10, "S Bellevue", "A", True, "S3, S5, S7, S9")
stations11 = Station(11, "S Bergfelde", "C", True, "S8") 
stations12 = Station(12, "S Bernau-Friedenstal", "C", True, "S2")
stations13 = Station(13, "S Betriensbanhof Rummelsburg", "B", True, "S3")
stations14 = Station(14, "S Beusselstrasse", "A", True, "S41, S42") 
stations15 = Station(15, "S Flughafen BER", "C", True, "S85, S9") 
stations16 = Station(16, "S Friederichfelde Ost", "B", True, "S5, S7, S75")
stations17 = Station(17, "S Gesundbrunnen", "A", True, "S1, S2, S25, S26, S41, S42")
stations18 = Station(18, "S Landsberger Allee", "A", True, "S41, S42, S8, S85")
stations19 = Station(19, "S Lichtenberg", "B", True, "S5, S7, S75")
stations20 = Station(20, "S Buch", "B", True, "S2")
stations21 = Station(21, "S Nordbanhof", "A", True, "S1, S2, S25, S26")
stations22 = Station(22, "S Pankow", "B", True, "S2, S26, S8")

#print(stations20)

#Here I will create the data for the trains

from train import Train
trains1 = Train(101, "345 DRG", 200, "active")
trains2 = Train(201, "567 DB", 300, "active")
trains3 = Train(301, "849 BRG", 300, "active")
trains4 = Train(401, "775 DB", 150, "inactive")
trains5 = Train(501, "866 DRG", 200, "active")
trains6 = Train(601, "478 DB", 300, "active")
trains7 = Train(701, "853 BRG", 200, "inactive")
trains8 = Train(801, "654 DB", 150, "active")
trains9 = Train(901, "859 DRG", 300, "active")
trains10 = Train(110,"965 DB", 300, "active")
trains11 = Train(181,"325 DB", 150, "active")
trains12 = Train(112,"724 BRG", 200, "inactive")
trains13 = Train(113,"245 DB", 200, "active")
trains14 = Train(114, "736 BRG", 300, "active")
trains15 = Train(115, "373 BRG", 200, "inactive")
trains16 = Train(116, "446 DB", 150, "inactive")
trains17 = Train(117, "216 DBR", 300, "active")
trains18 = Train(118, "007 BRG", 200, "active")
trains19 = Train(119, "726 DB", 150, "active")
trains20 = Train(200, "626 BRG", 300, "active")
trains21 = Train(210, "877 DB", 300, "active")
trains22 = Train(222, "772 BRG", 200, "active")



#Here I will cretae the data for the schedule 
from schedule import Schedule

schedule1 = Schedule(100, 101, 1, "08:00", "08:05")
schedule2 = Schedule(220, 201, 2, "14:00", "14:05")
schedule3 = Schedule(333, 301, 3, "18:46", "18:43")
schedule4 = Schedule(444, 401, 4, "06:00", "06:04")
schedule5 = Schedule(555, 501, 5, "22:04", "22:07")
schedule6 = Schedule(666, 601, 6, "05:00", "05:06")
schedule7 = Schedule(777, 701, 7, "17:23", "17:27")
schedule8 = Schedule(888, 801, 8, "02:00", "02:09")
schedule9 = Schedule(999, 901, 9, "19:14", "19:18")
schedule10 = Schedule(000, 110, 10, "07:39", "07:42")
schedule11 = Schedule(181, 111, 11, "11:11", "11:14")
schedule12 = Schedule(120, 112, 12, "12:12", "12:15")
schedule13 = Schedule(130, 113, 13, "13:55", "14:00")
schedule14 = Schedule(140, 114, 14, "20:05", "20:09")
schedule15 = Schedule(150, 115, 15, "23:31", "23:34")
schedule16 = Schedule(160, 116, 16, "01:16", "01:20")
schedule17 = Schedule(170, 117, 17, "17:59", "18:03")
schedule18 = Schedule(180, 118, 18, "19:56", "20:00")
schedule19 = Schedule(190, 119, 19, "23:17", "23:22")
schedule20 = Schedule(226, 200, 20, "00:37", "00:41")
schedule21 = Schedule(227, 210, 21, "06:36", "06:40")
schedule22 = Schedule(228, 222, 22, "22:22", "22:25")


# Here I will create the data from incident
from incident import Incident

incident1 = Incident(56, 101, "System failure", True)
incident2 = Incident(57, 201, "Cancellation", True)
incident3 = Incident(58, 301, "System failure", False)
incident4 = Incident(59, 401, "Weather delay", False)
incident5 = Incident(60, 501, "Signal error", True)
incident6 = Incident(61, 601, "System failure", True)
incident7 = Incident(62, 701, "Weather delay", False)
incident8 = Incident(63, 801, "Cancellation", False)
incident9 = Incident(64, 901, "Canecllation", False)
incident10 = Incident(65, 110, "Signal error", True)
incident11 = Incident(66, 111, "Weather delay", True)
incident12 = Incident(67, 112, "Delay", True)
incident13 = Incident(68, 113, "Delay", False)
incident14 = Incident(69, 114, "System failure", False)
incident15 = Incident(70, 115, "Cancellation", True)
incident16 = Incident(71, 116, "Signal error", True)
incident17 = Incident(72, 117, "Weather delay", True)
incident18 = Incident(73, 118, "Cancellation", True)
incident19 = Incident(74, 119, "Siganl error", False)
incident20 = Incident(75, 200, "Delay", True)
incident21 = Incident(76, 210, "System failure", False)
incident22 = Incident(77, 222, "Delay", True)


#Create the lists to group all the data 
stations = [stations1, stations2, stations3, stations4, stations5, stations6, stations7, stations8, stations9, stations10, stations11, stations12,stations13, stations14, stations15, stations16, stations17, stations18, stations19, stations20, stations21, stations22]
trains = [trains1, trains2, trains3, trains4, trains5, trains6, trains7, trains8, trains9, trains10, trains11, trains12, trains13, trains14, trains15, trains16, trains17, trains18, trains19, trains20, trains21, trains22]
schedules = [schedule1, schedule2, schedule3, schedule4, schedule5, schedule6, schedule7, schedule8, schedule9, schedule10, schedule11, schedule12, schedule13, schedule14, schedule15, schedule16, schedule17, schedule18, schedule19, schedule20, schedule21, schedule22]
incidents = [incident1, incident2, incident3, incident4, incident5, incident6, incident7, incident8, incident9, incident10, incident11, incident12, incident13, incident14, incident15, incident16, incident17, incident18, incident19, incident20, incident21, incident22]



#create the menu and its options
while True: 
    print(" S-Bahn Berlin Manager")
    print("1. Look stations")
    print("2. Look trains")
    print("3. Look schedule")
    print("4. Look incident")
    
    
    try:
        option = int(input("Choose an option: ")) #### message on the menu to write the option needed
    except ValueError:   # option in case the user write down something is not programmed
        print("Error, no valid option")
        continue
                          ## define the option on the menu
    if option == 1:
        for s in stations:
            print(s)
    elif option == 2:
        for t in trains:
            print(t)
    elif option == 3:
        for c in schedules:
            print(c)
    elif option == 4:
        for d in incidents:
            print(d)
    elif option == 5:
        print("Processing...")
        break  # stop the loop 
    else: 
        print("Not valid")  #condition


