

def is_even(son):
    return son % 2 == 0

def is_prime(son):
    if son<=1:
        return False
    for i in range(2,int(son**1/2+1)):
        if son%i==0:
            return False
    return True
