class Solution(object):
    def countTriples(self, n):
        c=0
        for a in range(1,n+1):
            for b in range(1,n+1):
                x=a*a
                y=b*b
                d=int((x+y)**0.5)
                if d<=n and x+y==d*d:
                    c+=1
        return c