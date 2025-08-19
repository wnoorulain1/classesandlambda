# Assignment 8 – Classes and Lambda (Complete Solutions)
# Author: (Your Name)

# ---------- Classes (Q1–Q10) ----------

# Q1) Integer <-> Roman
class RomanConverter:
    _int_to_roman = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),
                     (100,"C"),(90,"XC"),(50,"L"),(40,"XL"),
                     (10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
    _roman_to_int = {s:v for v,s in _int_to_roman}

    def to_roman(self, n:int)->str:
        if n<=0: raise ValueError("n must be positive")
        out=[]
        for v,s in self._int_to_roman:
            c,n=divmod(n,v); out.append(s*c)
        return "".join(out)

    def from_roman(self, r:str)->int:
        i=0; total=0
        while i<len(r):
            if i+1<len(r) and r[i:i+2] in self._roman_to_int:
                total+=self._roman_to_int[r[i:i+2]]; i+=2
            else:
                total+=self._roman_to_int[r[i]]; i+=1
        return total

# Q2) Valid parentheses
class BracketValidator:
    pairs={')':'(',']':'[','}':'{'}
    def is_valid(self,s:str)->bool:
        st=[]
        for ch in s:
            if ch in '([{': st.append(ch)
            elif ch in ')]}':
                if not st or st[-1]!=self.pairs[ch]: return False
                st.pop()
        return not st

# Q3) All unique subsets of distinct integers
class SubsetGenerator:
    def subsets(self, nums):
        res=[[]]
        for x in nums:
            res+= [r+[x] for r in res]
        res.sort(key=lambda a:(len(a),a))
        return res

# Q4) Two-sum indices (1-based)
class TwoSumFinder:
    def two_sum(self, numbers, target):
        seen={}
        for i,v in enumerate(numbers):
            need=target-v
            if need in seen: return seen[need]+1, i+1
            seen[v]=i

# Q5) Triplets that sum to zero
class ThreeSumZero:
    def three_sum(self, nums):
        nums=sorted(nums); n=len(nums); out=[]
        for i in range(n-2):
            if i and nums[i]==nums[i-1]: continue
            l,r=i+1,n-1
            while l<r:
                s=nums[i]+nums[l]+nums[r]
                if s==0:
                    out.append([nums[i],nums[l],nums[r]])
                    l+=1; r-=1
                    while l<r and nums[l]==nums[l-1]: l+=1
                    while l<r and nums[r]==nums[r+1]: r-=1
                elif s<0: l+=1
                else: r-=1
        return out

# Q6) Fast pow(x,n)
class Power:
    def pow(self,x:float,n:int)->float:
        if n==0: return 1.0
        if n<0: return 1.0/self.pow(x,-n)
        res=1.0; base=x
        while n:
            if n&1: res*=base
            base*=base; n>>=1
        return res

# Q7) Reverse string word-by-word
class WordReverser:
    def reverse_words(self,text:str)->str:
        return " ".join(reversed(text.split()))

# Q8) get_string / print_string (reverse)
class StringIOReverse:
    def __init__(self): self._t=""
    def get_string(self,text:str=None):
        self._t = "" if text is None else text
    def print_string(self): print(self._t[::-1])

# Q9) Circle with area & perimeter
class Circle:
    def __init__(self,radius:float): self.radius=float(radius)
    def area(self):
        from math import pi; return pi*self.radius*self.radius
    def perimeter(self):
        from math import pi; return 2*pi*self.radius

# Q10) Class name of an instance
def get_class_name(obj)->str: return obj.__class__.__name__

# ---------- Lambda (Q11–Q20) ----------

# Q11) add 15; multiply x*y
add15      = lambda n: n+15
multiply   = lambda x,y: x*y

# Q12) sort list of tuples by second item
def sort_tuples(data): return sorted(data, key=lambda t:t[1])

# Q13) sort list of dicts by 'color'
def sort_dicts_by_color(items): return sorted(items, key=lambda d:d['color'])

# Q14) startswith check
starts_with_char = lambda s,ch: s.startswith(ch)

# Q15) is number (int/float, optional leading -)
is_number = lambda s: s.replace('-','',1).replace('.','',1).isdigit() and s.count('.')<=1

# Q16) numbers divisible by 19 or 13
divisible_by_19_or_13 = lambda nums: list(filter(lambda n:(n%19==0) or (n%13==0), nums))

# Q17) sort matrix by row-sum
sort_matrix_by_row_sum = lambda m: sorted(m, key=lambda row: sum(row))

# Q18) contains upper, lower, digit, and len>=10
valid_complex_string = lambda s: (len(s)>=10 and any(c.isupper() for c in s)
                                  and any(c.islower() for c in s) and any(c.isdigit() for c in s))

# Q19) elements containing a substring
contains_substring = lambda items, sub: list(filter(lambda w: sub in w, items))

# Q20) sort mixed list: numbers first then strings
sort_mixed_list = lambda items: sorted(items, key=lambda x: (isinstance(x,str), x))

# ------------- Minimal demo (optional) -------------
if __name__ == "__main__":
    print("Q1:", RomanConverter().to_roman(58), RomanConverter().from_roman("XLII"))
    print("Q2:", BracketValidator().is_valid("()[]{}"))
    print("Q3:", SubsetGenerator().subsets([4,5,6]))
    print("Q4:", TwoSumFinder().two_sum([90,20,10,40,50,60,70],50))
    print("Q5:", ThreeSumZero().three_sum([-25,-10,-7,-3,2,4,8,10]))
    print("Q6:", Power().pow(2,10))
    print("Q7:", WordReverser().reverse_words("hello .py"))
    s=StringIOReverse(); s.get_string("abcdef"); print("Q8:", end=" "); s.print_string()
    c=Circle(3); print("Q9:", round(c.area(),2), round(c.perimeter(),2))
    print("Q10:", get_class_name(c))
    print("Q11:", add15(10), multiply(6,8))
    t=[('English',88),('Science',90),('Maths',97),('Social sciences',82)]; print("Q12:", sort_tuples(t))
    d=[{'make':'Nokia','model':216,'color':'Black'},{'make':'Mi Max','model':'2','color':'Gold'},{'make':'Samsung','model':7,'color':'Blue'}]
    print("Q13:", sort_dicts_by_color(d))
    print("Q14:", starts_with_char("python","p"))
    print("Q15:", is_number("123.45"), is_number("abc"))
    nums=[19,65,57,39,152,639,121,44,90,190]; print("Q16:", divisible_by_19_or_13(nums))
    print("Q17:", sort_matrix_by_row_sum([[1,2,3],[2,4,5],[1,1,1]]))
    print("Q18:", valid_complex_string("PaceWisd0m"))
    words=['red','black','white','green','orange']; print("Q19:", contains_substring(words,"ack"))
    mixed=[19,'red',12,'green','blue',10,'white','green',1]; print("Q20:", sort_mixed_list(mixed))
