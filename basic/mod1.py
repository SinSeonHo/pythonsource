# 확장자 py 인 것은 모두 모듈임


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


# 테스트용으로 외부에서 출력할때는 실행되지않도록 다음과같이 조건을 걸어줌
if __name__ == "__main__":
    print(add(5, 6))
    print(sub(16, 5))
