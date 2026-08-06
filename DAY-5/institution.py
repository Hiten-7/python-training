class institution:
    __institutionId = 0
    __institutionName = ""
    __noOfStudenetsPlaced = 0
    __noOfStudenetsCleared = 0
    __location = ""
    __grade = ""

    def __init__(self,institutionId,institutionName,noOfStudentsPlaced,noOfStudentsCleared,location,grade):
        self.__institutionId = institutionId
        self.__institutionName = institutionName
        self.__noOfStudenetsPlaced = noOfStudentsPlaced
        self.__noOfStudenetsCleared = noOfStudentsPlaced
        self.__location = location
        self.__grade = grade


    def getinstitutionId(self):
        return self.__institutionId 
    def setinstitutionId(self,institutionId):
        self.__institutionId = institutionId
    
    def getinstitutionName(self):
        return self.__institutionName
    def setinstitutionName(self,institutionName):
        self.__institutionName = institutionName
     
    def getnoOfStudenetsPlaced(self):
        return self.__noOfStudenetsPlaced
    def setnoOfStudenetsPlaced(self,noOfStudenetsPlaced):
        self.__noOfStudenetsPlaced = noOfStudenetsPlaced
     
    def getnoOfStudenetsCleared(self):
        return self.__noOfStudenetsCleared
    def setnoOfStudenetsCleared(self,noOfStudenetsCleared):
        self.__noOfStudenetsCleared = noOfStudenetsCleared
     
    def getlocation(self):
        return self.__location
    def setlocation(self,location):
        self.__location = location
     
    def getgrade(self):
        return self.__grade 
    def setgrade(self,grade):
        self.__grade = grade
    
class Solution:
    @staticmethod
    def FindNumClearncedByLoc(lst,location):
        sum = 0
        for institution in lst:
            if institution.getlocation() == location:
                sum += location.getnoOfStudenetsCleared()
        return sum
    
    @staticmethod
    def updateInstitutionGrade(institutionName,lst):
        rating = 0
        for institution in lst:
            if institution.getinstitutionName == institutionName:
                rating = (institutionName.getnoOfStudenetsPlaced *100)/(institutionName.getnoOfStudenetsCleared)
                
                if rating>=80:
                    institutionName.setgrade = "A"
                else :
                    institutionName.setgrade = "B"