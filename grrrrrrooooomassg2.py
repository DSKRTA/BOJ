# 코드 출처: 최영규, 천인국 지음, "파이썬으로 쉽게 배우는 자료구조(개정판)", 생능출판사, 2024.
class ArrayStack :
    def __init__( self, capacity ):	        # 생성자 정의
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
            self.top += 1 #top의 값을 1 키운다
            self.array[self.top] = item #가장 높은 위치에 아이템을 넣는다다
    
    def pop( self ):
        if not self.isEmpty():
            ### No1. pop 로직을 구현하세요. ###
            self.top -= 1 # top값을 하나 낮추고 원래 top자리에 있던 값을 반환한다다
            return self.array[self.top+1] 
        
    
    def peek( self ):
        if not self.isEmpty():
            ### No1. peak 로직을 구현하세요. ###
            return self.array[self.top] #가장 높이있는 값을 반환한다.
    
    def __str__(self ) :
        return str(self.array[0:self.top+1][::-1])
    
    def size( self ) : return self.top+1

def isValidPos(x, y, maze, N):
    ### No 2. isValidPos 함수 구현
    if 0<= x <N and 0<= y <N: #x 와 y가 미로의 범위 안에 있는 지 확인한다.
        if maze[y][x] == 'x' or maze[y][x] == '0': # 해당 좌표에 해당되는 미로의 칸이 이동가능한 칸인지 확인한다
            return True
    else:
        return False

def DFS(maze, N, start_x, start_y):
    print("DFS:")
    stack = ArrayStack(100)
    stack.push((start_x, start_y))
    
    while not stack.isEmpty():
        here = stack.pop()
        print(here, end='->')
        (x, y) = here
        
        if maze[y][x] == 'x':
            return True
        else:
            ### No2. DFS 탐색 로직 구현
            maze[y][x] = '.'
            if isValidPos(x, y-1, maze, N): #교재 코드를 참고했습니다.
                stack.push((x, y-1)) #교재 코드를 참고했습니다.
            if isValidPos(x, y+1, maze, N):#교재 코드를 참고했습니다.
                stack.push((x, y+1))#교재 코드를 참고했습니다.
            if isValidPos(x-1, y, maze, N):#교재 코드를 참고했습니다.
                stack.push((x-1, y))#교재 코드를 참고했습니다.
            if isValidPos(x+1, y, maze, N):#교재 코드를 참고했습니다.
                stack.push((x+1, y))#교재 코드를 참고했습니다.
        
        print(" 현재 스택: ", stack)
    
    return False

###### 아래 코드를 수정하지 마세요. ######
if __name__ == '__main__':
    N = int(input())
    maze = []
    
    for _ in range(N):
        maze.append(list(input().split()))
    
    start_x, start_y = map(int, input().split())
    
    result = DFS(maze, N, start_x, start_y)
    if result:
        print(" --> 미로탐색 성공")
    else:
        print(" --> 미로탐색 실패")