class INDIA():

    def capital(self):
        print("New Delhi is the capital of INDIA")
    def language(self):
        print("Hindi is the widely spoken language in INDIA")
    def type(self):
        print("INDIA is a developing country")

class USA():

    def capital(self):
        print("Washington D.C. is the capital of the USA")
    def language(self):
        print("English is the widely spoken language in the USA")
    def type(self):
        print("USA is a developed country")

obj_ind=INDIA()
obj_usa=USA()

for country in (obj_ind,obj_usa):
    country.capital()
    country.language()
    country.type()



