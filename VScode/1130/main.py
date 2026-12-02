import hello

from hello import Person

def user_prt():
    print('user-prt 함수입니다')


if __name__=='__main__':
    print('hello world')
    user_prt()
    hello.hi()
    print(hello.hello)
    #p1=hello.Person('aa')
    p2=Person('홍길동')
    print(p2)