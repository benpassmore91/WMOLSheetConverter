import unittest
import csv
import datetime
from dateutil.relativedelta import relativedelta
import random

currentdate = datetime.datetime.now()

class FileConvert(unittest.TestCase):

        def test_convert(self):
            Day1Session1 = []
            Day1Session2=[]
            Day2Session1=[]
            Day2Session2=[]
            f = open("SpringChampsSignupSheet.csv", "r")
            print("file opened")
            wfile = open("SpringChampsOLSheet.csv", "wb")
            writefile = csv.writer(wfile, delimiter=',')
            firstrow = ['Day', 'Session', 'Platform', 'Flight', 'Name', 'Sex', 'Equipment', 'Division1', 'Division2', 'Division3', 'Event1', 'Age', 'MemberID', 'Country', 'State', 'Lot', 'Team', 'Guest', 'CanBreakRecords', 'Instagram', 'Notes']
            writefile.writerow(firstrow)
            csvfile = csv.reader(f, delimiter=',')
            first= True
            for line in csvfile:
#                print line
                if first:
                    first= False
                    dayindex = line.index("Day")
                    sessionindex = line.index("Session")
                    platformindex = line.index("Platform")
                    flightindex = line.index("Flight")
                    nameindex = line.index("Name")
                    altindex = line.index("shortened/alternate")
                    dobindex = line.index("Date of Birth")
                    divindex = line.index("Lifter Division")
                    classindex = line.index("Weight Class")
                    agecatindex = line.index("Age Category")
                    equippedindex = line.index("Classic or Equipped")
                    totesimateindex = line.index("Total Estimate - kg")
                    totpbindex = line.index("Total PB - kg")
                    sqpbindex = line.index("Squat PB - kg")
                    bpdindex = line.index("Bench PB - kg")
                    dlpbindex = line.index("Deadlift PB - kg")
                    goalsindex = line.index("Any goals for the comp (nats qualification, divisional records, PB's)")
                    compsindex = line.index("Is this your first competition")
                    instagramindex = line.index("Instagram Handle")
                else:
                    if line[classindex].startswith('Mens'):
                        liftersex = 'M'
                    else:
                        liftersex = 'F'

                    if line[equippedindex].startswith('Classic'):
                        equippment = "Sleeves"
                    else:
                        equippment = "Single-ply"

                    if line[agecatindex] == 'Open':
                        division1 = liftersex +'R-O'
                        division2 = ''
                    if line[agecatindex] == 'Masters 1':
                        division1 = liftersex + 'R-M1'
                        division2 = liftersex + 'R-O'
                    if line[agecatindex] == 'Masters 2':
                        division1 = liftersex + 'R-M2'
                        division2 = liftersex + 'R-O'
                    if line[agecatindex] == 'Masters 3':
                        division1 = liftersex + 'R-M3'
                        division2 = liftersex + 'R-O'
                    if line[agecatindex] == 'Masters 4':
                        division1 = liftersex + 'R-M4'
                        division2 = liftersex + 'R-O'
                    if line[agecatindex] == 'Junior':
                        division1 = liftersex + 'R-Jr'
                        division2 = liftersex + 'R-O'
                    if line[agecatindex] == 'Sub Junior':
                        division1 = liftersex + 'R-Sj'
                        division2 = liftersex + 'R-O'
                    division3 = ''
                    dateofbirth = line[dobindex]
                    if dateofbirth == '':
                        dob = ''
                    else:
                        dob = datetime.datetime.strptime(dateofbirth, "%m/%d/%Y")
                    lifterage = relativedelta(currentdate,dob).years
                    weightcat = line[classindex].split("-",1)
                    lifterteam = weightcat[1]
                    if lifterteam.endswith("+"):
                        lifterteam = lifterteam[0:-3]+"+"
                    else:
                        lifterteam = lifterteam[0:-2]
                    if line[divindex] == "West Midlands":
                        lifterguest = ''
                        liftercbr = ''
                    else:
                        lifterguest = 'Yes'
                        liftercbr = 'No'
                    if line[instagramindex] == '':
                        lifterinsta = ''
                    else:
                        if line[instagramindex].startswith("@"):
                            instahand = line[instagramindex]
                            lifterinsta = instahand[1:]
                        else:
                            lifterinsta = line[instagramindex]
                    lifternotes = ''
                    if line[altindex]!='':
                        lifternotes = 'Prefered Name - '+line[altindex]+ ', '
                    lifternotes = lifternotes + 'Total Estimate - '+line[totesimateindex]+ ", PBs - Total: "+line[totpbindex] +" Squat: "+line[sqpbindex]+" Bench: "+line[bpdindex]+ " Dead:" +line[dlpbindex]+", First Comp - "
                    if line[compsindex].startswith("Yes"):
                        lifternotes = lifternotes + "Yes"
                    else:
                        lifternotes = lifternotes + "No"
                    if line[goalsindex] != "":
                        lifternotes = lifternotes +", Goals - "+line[goalsindex]

                    lifterline = [int(line[dayindex]), int(line[sessionindex]), int(line[platformindex]), line[flightindex], line[nameindex], liftersex, equippment, division1, division2, division3, 'SBD', lifterage, '', '', '', '', lifterteam, lifterguest, liftercbr, lifterinsta, lifternotes]
                    print (lifterline)
                    if lifterline[0] == 1:
                        if lifterline[1] == 1:
                            Day1Session1.append(lifterline)
                        else:
                            Day1Session2.append(lifterline)
                    else:
                        if lifterline[1] == 1:
                            Day2Session1.append(lifterline)
                        else:
                            Day2Session2.append(lifterline)
            d1session1lifters = len(Day1Session1)
            d1session2lifters = len(Day1Session2)
            d2session1lifters = len(Day2Session1)
            d2session2lifters = len(Day2Session2)
            print (d1session1lifters)
            print (d1session2lifters)
            print (d2session1lifters)
            print (d2session2lifters)
            d1s1lotnumbers = random.sample(range(1,101), d1session1lifters)
            d1s2lotnumbers = random.sample(range(101,201), d1session2lifters)
            d2s1lotnumbers = random.sample(range(201, 301), d2session1lifters)
            d2s2lotnumbers = random.sample(range(301, 401), d2session2lifters)
            for lifter in Day1Session1:
                lifter[15] = d1s1lotnumbers.pop(0)
                writefile.writerow(lifter)
            for lifter in Day1Session2:
                lifter[15] = d1s2lotnumbers.pop(0)
                writefile.writerow(lifter)
            for lifter in Day2Session1:
                lifter[15] = d2s1lotnumbers.pop(0)
                writefile.writerow(lifter)
            for lifter in Day2Session2:
                lifter[15] = d2s2lotnumbers.pop(0)
                writefile.writerow(lifter)

