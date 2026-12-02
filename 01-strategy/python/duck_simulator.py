from abc import ABC, abstractmethod

class Duck(ABC):

    def __init__(self):
        self.quack_behavior = None
        self.fly_behavior = None

    @abstractmethod
    def display(self):
        pass

    def perform_fly(self):
        self.fly_behavior.fly()

    def perform_quack(self):
        self.quack_behavior.quack()

    def set_quack(self, quack):
        self.quack_behavior = quack

    def set_fly(self, fly):
        self.fly_behavior = fly

    def swim(self):
        print("All ducks float, even decoys!!")


class QuackBehavior(ABC):

    @abstractmethod
    def quack(self):
        pass


class FlyBehavior(ABC):

    @abstractmethod
    def fly(self):
        pass


class Quack(QuackBehavior):
    def quack(self):
        print("Quack!!")


class Squeak(QuackBehavior):
    def quack(self):
        print("Squeak!!")


class MuteQuack(QuackBehavior):
    def quack(self):
        print("...")


class FlyWithWings(FlyBehavior):
    def fly(self):
        print("I'm flying!!")


class FlyNoWay(FlyBehavior):
    def fly(self):
        print("I'm falling!!")


class MallardDuck(Duck):
    def __init__(self):
        super().__init__()
        self.quack_behavior = Quack()
        self.fly_behavior = FlyWithWings()

    def display(self):
        print("I'm a real Mallard Duck!")


class RubberDuck(Duck):
    def __init__(self):
        super().__init__()
        self.quack_behavior = Squeak()
        self.fly_behavior = FlyNoWay()

    def display(self):
        print("I'm a real Rubber Duck")


josh = MallardDuck()
josh.perform_fly()
josh.perform_quack()
mr_duck = RubberDuck()
mr_duck.perform_fly()
mr_duck.perform_quack()
josh.set_fly(FlyNoWay())
josh.perform_fly()
