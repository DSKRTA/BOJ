import sys
input = sys.stdin.read

def is_balanced(sentence):
    stack = []
    for char in sentence:
        if char == '(' or char == '[':
            stack.append(char)
        elif char == ')':
            if stack and stack[-1] == '(':
                stack.pop()
            else:
                return "no"
        elif char == ']':
            if stack and stack[-1] == '[':
                stack.pop()
            else:
                return "no"
    return "yes" if not stack else "no"

def main():
    sentences = input().splitlines()
    answers = []
    for sentence in sentences:
        if sentence == ".":
            break
        answers.append(is_balanced(sentence))
    
    print("\n".join(answers))
    
main()