# 코드 출처: 최영규, 천인국 지음, "파이썬으로 쉽게 배우는 자료구조(개정판)", 생능출판사, 2024.
class ArrayStack :
    def __init__( self, capacity ):	      # 생성자 정의
        self.capacity = capacity		      # 용량(고정)
        self.array = [None]*self.capacity	# 요소들을 저장할 배열
        self.top = -1			                # 스택 상단의 인덱스
    
    # 코드 1.2b: 스택 클래스의 연산들
    def isEmpty( self ) :
        return self.top == -1
    
    def isFull( self ) :
        return self.top == self.capacity-1
    
    def push( self, item ):
        if not self.isFull() :
            ### No1. push 로직을 구현하세요. ###
            self.top+=1 #교재코드입니다.
            self.array[self.top] = item #교재코드입니다.
    
    def pop( self ):
        if not self.isEmpty():
            ### No1. pop 로직을 구현하세요. ###
            self.top -= 1 #교재코드입니다.
            return self.array[self.top+1] #교재코드입니다.
    
    def peek( self ):
        if not self.isEmpty():
            ### No1. peak 로직을 구현하세요. ###
            return self.array[self.top] #교재코드입니다.
    
    def __str__(self ) :
        return str(self.array[0:self.top+1])
    
    def size( self ) : return self.top+1

def evalPostfix( expr ):
    s = ArrayStack(100)
    
    ### No2. 후위 표기 수식을 계산하는 로직을 구현하세요. ###
    for token in expr:
        if token in '+-*/%': # 교재 코드를 기반으로 % 기능을 추가하여 작성했습니다.
            val2 = s.pop()
            val1 = s.pop()
            if (token == '+'):
                s.push(val1+val2)
            elif (token == '-'):
                s.push(val1-val2)
            elif (token == '*'):
                s.push(val1*val2)
            elif (token == '/'):
                s.push(val1/val2)
            elif (token == '%'):
                s.push(val1%val2)
        else:
            s.push(float(token))
            
    return s.pop()

# 코드 4.6: 연산자의 우선순위 계산 함수
def precedence (op):
    ### No3. 입력받은 연산자의 우선순위(정수)를 반환하는 함수를 구현하세요. ###
    if op == '(' or op == ')': # 교재코드를 기반으로 %를 추가하여 작성하였습니다.
        return 2
    if op == '*' or op == '/' or op == '%':
        return 1
    if op == '+' or op == '-':
        return 0

# 코드 4.7: 중위 표기 수식의 후위식 변환 
def Infix2Postfix( expr ):
    s = ArrayStack(100)
    output = []
    
    ### No4. 중위 표기 수식을 후위 표기 수식으로 변환하는 로직을 구현하세요. ###
    for term in expr: #교재 코드에 %를 추가하여 작성하였습니다. 
        if term == '(':
            s.push('(')
        elif term == ')':
            while not s.isEmpty():
                op = s.pop()
                if op =='(':
                    break
                else:
                    output.append(op)
        elif term in '+-*/%':
            while not s.isEmpty():
                op = s.peek()
                if op == '(' or precedence(term) > precedence(op): #교재 코드에서 변경점을 준다. (일 때 조건을 추가한다.
                    break
                output.append(s.pop())
            s.push(term)
        else:
            output.append(term)

    while not s.isEmpty() :
        output.append(s.pop())
    
    return output

###### 아래 코드를 수정하지 마세요. ######
if __name__ == "__main__":
    
    infix = input()
    infix = infix.split()
    
    postfix = Infix2Postfix(infix)
    print('[INFIX] : ', infix)
    print('[POSTFIX] : ', postfix)
    
    result = evalPostfix(postfix)
    print('[RESULT] : ', result)