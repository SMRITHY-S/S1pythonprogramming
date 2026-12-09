class Time:
    def __init__(self,hr,m,s):
        self.hr=hr
        self.m=m
        self.s=s
    def add(self,other):
        s=self.s+other.s
        m=self.m+other.m+s//60
        hr=self.hr+other.m//60

        s=s%60
        m=m%60

        print("Added Time:",hr,":",m,":",s)

t1 = Time(2,65,70)
t2 = Time(1,30,20)

t1.add(t2)
        
