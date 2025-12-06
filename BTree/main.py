class Status:
    SUCCESS = 1
    FAILURE = 2
    RUNNING = 3


class Node:
    def __init__(self, name):
        self.name = name
        # self.children = []
        # self.status = Status.RUNNING

    def tick(self, state):
        raise NotImplementedError()


class Selector(Node):
    def __init__(self, name, children):
        super().__init__(name)
        self.children = children

    def tick(self, state):
        for child in self.children:
            status = child.tick(state)
            if status == Status.SUCCESS or status == Status.RUNNING:
                return status

        return Status.FAILURE


class Sequence(Node):
    def __init__(self, name, children):
        super().__init__(name)
        self.children = children

    def tick(self, state):
        for child in self.children:
            status = child.tick(state)
            if status == Status.FAILURE or status == Status.RUNNING:
                return status

        return Status.SUCCESS


class Action(Node):
    def __init__(self, name, param_index=None):
        super().__init__(name)
        self.param_index=param_index

    def tick(self,state):
        pass
        # return Status.SUCCESS

class Condition(Node):
    def __init__(self,name,param_index):
        super().__init__(name)
        self.param_index=param_index

    
    def tick(self,state):
        pass


