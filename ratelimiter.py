import time
from fastapi import HTTPException, Request

class Tokenbucket:
    def __init__(self,capacity,refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity                      
        self.last_refill = time.monotonic()         

    def refill(self):
        now = time.monotonic()                                                   
        elapsed = now - self.last_refill                               
        new_tokens = elapsed * self.refill_rate                         
        self.tokens = min(
            self.capacity,                                                          
            self.tokens + new_tokens                
        )

        self.last_refill = now                       

    def consume(self):
        self.refill()
        if self.tokens > 0: 
            self.tokens -= 1                         
            return True
        else:
            return False


buckets = {}
def rateLimiter(request:Request):
    ip = request.client.host
    if ip not in buckets:
        buckets[ip] = Tokenbucket(6,2)
    bucket = buckets[ip]
    if not bucket.consume():
        raise HTTPException(status_code=429,detail="Too many requests")
    