class UnderAgeError(Exception):
    pass

class InvalidAgeError(Exception):
    pass



class AgeVerification:
    def set_age(self,age):
        try:
            if age < 0:
                raise ValueError
            elif age < 18:
                raise UnderAgeError
            elif age>100:
                raise InvalidAgeError

            else:
                print("Valid Age")


        except ValueError as e:
            print(e)

        except UnderAgeError as e:
            print(e)

        except InvalidAgeError as e:
            print(e)


        finally:
            print("Age Verification")



s=AgeVerification()
s.set_age(20)
s.set_age(100)
s.set_age(0)