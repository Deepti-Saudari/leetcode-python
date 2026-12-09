class Solution:
    def secondHighest(self, s: str) -> int:
        max1=-1
        max2=-1
        for i in s:
            if i.isdigit():
                if int(i)>max1:
                    max1=int(i)
        for i in s:
            if i.isdigit():
                if int(i)>max2 and int(i)!=max1:
                    max2=int(i)         
        return  -1 if max2<0 else max2
        