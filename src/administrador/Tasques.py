

class Tasques():

    def __init__ (self):
        self.tasques = []
        self.target = None 

    def getTasques(self):
        return self.tasques
    
    def getTarget(self):
        return self.target
    
    def afegirTasca(self, tasques):
        self.tasques.append(tasques)
        
    def setTarget(self, target):
        self.target = target
    
    if __name__== "__main___":
        vehicle = Vehicle()
        tasques = Tasques()
        tasques.setTarget(vehicle)
        assert tasques.getTarget is vehicle

    


    

