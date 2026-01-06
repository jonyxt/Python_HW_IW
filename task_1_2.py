class Stack:

    def __init__(self):
        self.values = []

    def is_empty(self):
        """проверка стека на пустоту. Метод возвращает True или False"""
        return len(self.values) == 0

    def push(self, new_value):
        """добавляет новый элемент на вершину стека. Метод ничего не возвращает"""
        self.values.append(new_value)

    def pop(self):
        """удаляет верхний элемент стека. Стек изменяется. Метод возвращает верхний элемент стека"""
        if self.is_empty():
            return None
        return self.values.pop(-1)

    def peek(self):
        """возвращает верхний элемент стека, но не удаляет его. Стек не меняется"""
        if self.is_empty():
            return None
        return self.values[-1]

    def size(self):
        """возвращает количество элементов в стеке"""
        return len(self.values)


def test_brackets(item: str):
    matching_brackets = {
        '(': ')',
        '{': '}',
        '[': ']'
    }
    new_stack = Stack()
    for i in item:
        if i in matching_brackets:
            new_stack.push(i)
        elif i in matching_brackets.values():
            if new_stack.is_empty():
                return print('Несбалансированно')
            if matching_brackets[new_stack.pop()] != i:
                return print('Несбалансированно')
    if new_stack.is_empty():
        return print('Сбалансированно')



test_1 = '(((([{}]))))'
test_2 = '[([])((([[[]]])))]{()}'
test_3 = '{{[()]}}'
test_4 = '}{}'
test_5 = '{{[(])]}}'
test_6 = '[[{())}]'

test_brackets(test_1)
test_brackets(test_2)
test_brackets(test_3)
test_brackets(test_4)
test_brackets(test_5)
test_brackets(test_6)