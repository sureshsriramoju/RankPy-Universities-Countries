
countries = None
allUnivs = None

def readFiles(UniFileName, capitalsFileName):
    global countries
    global allUnivs
    try:
        #using with/as clause to open the files.
        with open(UniFileName) as UniFile, open(capitalsFileName) as capitalFile:
            countries = capitalFile.readlines()     #reading full content in countries.csv file.
            countries = [(line.split(',')[0], line.split(',')[1], line.split(',')[5].strip()) for line in countries]
            #(county, capital, continent)
            dict_countries = {name: (capital, continent) for (name, capital, continent) in countries}
            
            lst_Universities = UniFile.readlines()[1:]

            allUnivs = dict()

            #
            for line in lst_Universities:#jsdhsdb\n, fdgfs\n
                oneUniversity = dict()
                lst_values = line.strip().split(',')
                oneUniversity['intrank'] = lst_values[1]
                oneUniversity['name'] = lst_values[2]
                oneUniversity['country'] = lst_values[3]
                oneUniversity['natrank'] = lst_values[4]
                oneUniversity['degrees'] = lst_values[5].split('-')
                oneUniversity['cost'] = lst_values[6]
                oneUniversity['score'] = lst_values[7]
                oneUniversity['capital'] =  dict_countries.get(lst_values[3])[0] if dict_countries.get(lst_values[3], None) else None
                oneUniversity['contient'] = dict_countries.get(lst_values[3])[1] if dict_countries.get(lst_values[3], None) else None
                allUnivs[lst_values[0]] = oneUniversity
                #print("allUnivs[lst_values[0]] are ............",allUnivs[lst_values[0]])
                
    except IOError :
        return False

    return allUnivs





def findCountryByName(countryName, countries):
    for (indx, (name, capital, contient)) in enumerate(countries):
        if name.upper()==countryName.upper(): return countries[indx]
    else: return False



def getAllCodes(allUnivs):
   return allUnivs.keys()



def getDistinctCountries(allUnivs):
    distinctCountries = {v['country'] for (k, v) in allUnivs.items()}
    return distinctCountries




def getDistinctContinents(allUnivs):
    distinctContinents = {v['contient'] for (k, v) in allUnivs.items()}
    return distinctContinents



def getTopIntRank(countryName, allUnivs):
    lst_country_univs = [v for (k, v) in allUnivs.items() if (v['country']).upper()==countryName.upper()]
    top_rank = None
    top_rank_univ = None
    for dct in lst_country_univs:
        if top_rank:
            if int(dct['intrank'])<top_rank:
                top_rank = int(dct['intrank'])
                top_rank_univ = dct
        else:
            top_rank = int(dct['intrank'])
            top_rank_univ = dct


    return (top_rank_univ['intrank'], top_rank_univ['name'])



def getTopNatRank(countryName, allUnivs):
    lst_country_univs = [v for (k, v) in allUnivs.items() if v['country'] == countryName]
    top_nat_rank = None
    top_nat_rank_univ = None
    for dct in lst_country_univs:
        if top_nat_rank:
            if int(dct['natrank']) < top_nat_rank:
                top_nat_rank = int(dct['natrank'])
                top_nat_rank_univ = dct
        else:
            top_nat_rank = int(dct['natrank'])
            top_nat_rank_univ = dct

    return (top_nat_rank_univ['natrank'], top_nat_rank_univ['name'])




def getAvgScore(countryName, allUnivs):
    lst_country_univs = [v for (k, v) in allUnivs.items() if v['country'] == countryName]
    score_sum = 0.0
    for dct in lst_country_univs:
        score_sum += float(dct['score'])

    avg_score = 0.0
    if len(lst_country_univs)>0:
        avg_score = round(score_sum/len(lst_country_univs), 2)

    return avg_score




def getRelativeScoreContinent(countryName, allUnivs):
    avg_score = getAvgScore(countryName, allUnivs)
    lst_country_univs = [v for (k, v) in allUnivs.items() if v['country'] == countryName]
    selContinent = None
    if len(lst_country_univs)>0: selContinent = (lst_country_univs[0]).get('contient')
    lst_continet_univs = [v for (k, v) in allUnivs.items() if v['contient'] == selContinent]

    maxScore = 0
    for dct in lst_continet_univs:
        if float(dct['score']) > maxScore: maxScore =  float(dct['score'])

    return round((100*avg_score)/maxScore, 2)



def getUnivWithCapital(countryName, allUnivs):
    dt_country_univs = {k: v for (k, v) in allUnivs.items() if v['country'] == countryName}

    lst_codes= []
    for (k, v) in dt_country_univs.items():
        #if (v['name'].upper().find(v['capital'].upper())!=-1): lst_codes.append(k)
        lst_codes.append(k)

    return lst_codes



def studyInOnePlace(countryName, degrees, budget, allUnivs):
    dt_country_univs = {k : v for (k, v) in allUnivs.items() if v['country'] == countryName}
    lst_potential_univs = []
    for k, dct in dt_country_univs.items():

        set_given_degrees = set(degrees)
        #set_given_degrees = set([eachdegree.upper() for eachdegree in degrees])
        set_univ_degrees = set(dct['degrees'])
        if (len(set_given_degrees) == len(set_given_degrees.intersection(set_univ_degrees))) and (budget >= len(degrees)*int(dct['cost'])): lst_potential_univs.append(k)

    return lst_potential_univs




def studyInTwoPlaces(firstCode, firstDegree, secondCode, secondDegree, budget, allUnivs):
    status = False
    dtFirstDegreeUniv = allUnivs.get(firstCode, None)
    dtSecondDegreeUniv = allUnivs.get(secondCode, None)

    if dtFirstDegreeUniv and dtSecondDegreeUniv:
        if firstDegree in dtFirstDegreeUniv.get('degrees') and secondDegree in dtSecondDegreeUniv.get('degrees'):
            if dtFirstDegreeUniv.get('intrank') < dtSecondDegreeUniv.get('intrank'):
                movingCost = 0
                if dtFirstDegreeUniv.get('country') == dtSecondDegreeUniv.get('country'): movingCost = 500
                elif dtFirstDegreeUniv.get('contient') == dtSecondDegreeUniv.get('contient'): movingCost = 2000
                else: 
                    movingCost = 5000

                if int(dtFirstDegreeUniv.get('cost')) + int(dtSecondDegreeUniv.get('cost')) + movingCost <= budget: 
                    status = True

            else: 
                raise ValueError('Something went wrong!')
        else: 
            raise ValueError('Something went wrong!')
    else: 
        raise ValueError('Something went wrong!')

    return status


if __name__=='__main__':
    UniFileName = r'universities.csv'
    capitalsFileName = r'capitals.csv'
    readFiles(UniFileName, capitalsFileName)
    #print(getUnivWithCapital('USA', allUnivs))
    print(allUnivs)
    print("Find country by name", findCountryByName('india', countries))
    print("All Codes", getAllCodes(allUnivs))
    print("Distinct Countries", getDistinctCountries(allUnivs))
    print("Distinct Continents", getDistinctContinents(allUnivs))
    print("Int Rank", getTopIntRank('Germany', allUnivs))
    print("Nat Rank", getTopNatRank('Japan', allUnivs))
    print("Avg score", getAvgScore('USA', allUnivs))
    print("Relative Score of Continent", getRelativeScoreContinent('United Kingdom', allUnivs))
    print("Get Uni With Capital", getUnivWithCapital('Japan', allUnivs))
    print("Study in one place", studyInOnePlace('Japan', ['Diploma', 'PhD'], 25000, allUnivs))
    print("Study in two Places", studyInTwoPlaces('JDBS', 'Diploma', 'OTTE', 'PhD', 40000, allUnivs))