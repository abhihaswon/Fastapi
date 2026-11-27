import bcrypt


def hashing(password:str):
    salt = bcrypt.gensalt()
    bytesPass = password.encode('utf-8')
    hash =  bcrypt.hashpw(bytesPass,salt)
    return hash.decode('utf-8')

def checkHash(password:str,hash:str):
    
    isMatch = bcrypt.checkpw(password.encode('utf-8'),hash.encode('utf-8'))
    return isMatch